#!/usr/bin/env python3
"""
Audio naar YouTube Video Converter
Zet m4a audiobestanden om naar een video met afbeelding en YouTube beschrijving.
"""

import os
import sys
import re
import subprocess
from pathlib import Path
from datetime import timedelta
from typing import List, Tuple, Optional
from dataclasses import dataclass


@dataclass
class AudioTrack:
    """Representatie van een audiotrack."""
    nummer: int
    titel: str
    bestandspad: Path
    duur: float  # in seconden


class AudioToYouTubeConverter:
    """Converteert audio bestanden naar YouTube video met afbeelding en beschrijving."""

    def __init__(self, 
                 invoer_dir: str,
                 afbeelding_pad: Optional[str] = None,
                 output_bestand: str = "output.mp4",
                 resolutie: str = "1080p"):
        """
        Args:
            invoer_dir: Directory met m4a bestanden
            afbeelding_pad: Optioneel pad naar afbeelding
            output_bestand: Naam van output video bestand
            resolutie: Video resolutie (720p, 1080p, 1440p)
        """
        self.invoer_dir = Path(invoer_dir)
        self.afbeelding_pad = Path(afbeelding_pad) if afbeelding_pad else None
        self.output_bestand = Path(output_bestand)
        self.resolutie = resolutie
        self.tracks: List[AudioTrack] = []
        
        # Resolutie mappings
        self.resolutie_mapping = {
            "720p": "1280:720",
            "1080p": "1920:1080",
            "1440p": "2560:1440"
        }

    def valideer_invoer(self) -> bool:
        """Valideer invoer directory en afbeelding."""
        if not self.invoer_dir.exists():
            print(f"❌ Invoer directory '{self.invoer_dir}' bestaat niet.")
            return False
        
        if not self.invoer_dir.is_dir():
            print(f"❌ '{self.invoer_dir}' is geen directory.")
            return False
        
        m4a_bestanden = list(self.invoer_dir.glob("*.m4a"))
        if not m4a_bestanden:
            print(f"❌ Geen m4a bestanden gevonden in '{self.invoer_dir}'.")
            return False
        
        if self.afbeelding_pad and not self.afbeelding_pad.exists():
            print(f"❌ Afbeelding '{self.afbeelding_pad}' bestaat niet.")
            return False
        
        print(f"✓ Invoer gevalideerd: {len(m4a_bestanden)} audiobestanden gevonden")
        return True

    def laad_tracks(self) -> bool:
        """Laad en parse alle m4a bestanden."""
        m4a_bestanden = sorted(self.invoer_dir.glob("*.m4a"))
        
        for bestand in m4a_bestanden:
            # Parse bestandsnaam: <nummer>-<titel>.m4a
            match = re.match(r"(\d+)[-._ ](.+)\.m4a$", bestand.name, re.IGNORECASE)
            if not match:
                print(f"⚠ Bestand '{bestand.name}' volgt niet het formaat: <nummer>-<titel>.m4a")
                continue
            
            nummer = int(match.group(1))
            titel = match.group(2).strip()
            
            # Haal duur op
            duur = self._get_audio_duration(bestand)
            if duur is None:
                print(f"⚠ Kon duur niet bepalen voor '{bestand.name}', overgeslagen")
                continue
            
            track = AudioTrack(nummer, titel, bestand, duur)
            self.tracks.append(track)
            print(f"✓ Geladen: {nummer:02d}. {titel} ({self._format_time(duur)})")
        
        if not self.tracks:
            print("❌ Geen geldige audiobestanden geladen.")
            return False
        
        return True

    @staticmethod
    def _get_audio_duration(bestandspad: Path) -> Optional[float]:
        """Bepaal de duur van een audiobestand in seconden."""
        try:
            result = subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-of", "default=noprint_wrappers=1:nokey=1:noprint_wrappers=1",
                 str(bestandspad)],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.stdout.strip():
                return float(result.stdout.strip())
        except (subprocess.TimeoutExpired, ValueError, FileNotFoundError):
            pass
        return None

    @staticmethod
    def _format_time(seconden: float) -> str:
        """Zet seconden om naar HH:MM:SS formaat."""
        return str(timedelta(seconds=int(seconden)))

    def _create_silent_audio(self, duur: float, output: Path) -> bool:
        """Maak stille audio track van gegeven duur."""
        try:
            subprocess.run(
                ["ffmpeg", "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=mono",
                 "-t", str(duur), "-q:a", "9", "-acodec", "libmp3lame",
                 str(output), "-y"],
                capture_output=True,
                timeout=30
            )
            return output.exists()
        except subprocess.TimeoutExpired:
            return False

    def _create_afbeelding_video(self, 
                                 afbeelding: Path,
                                 duur: float,
                                 output: Path) -> bool:
        """Maak video van afbeelding met gegeven duur."""
        try:
            resolutie_str = self.resolutie_mapping.get(self.resolutie, "1920:1080")
            subprocess.run(
                ["ffmpeg", "-loop", "1", "-i", str(afbeelding),
                 "-c:v", "libx264", "-pix_fmt", "yuv420p",
                 "-video_track_timescale", "24000",
                 "-vf", f"scale={resolutie_str}:force_original_aspect_ratio=decrease,"
                        f"pad={resolutie_str}:(ow-iw)/2:(oh-ih)/2:color=black",
                 "-t", str(duur), str(output), "-y"],
                capture_output=True,
                timeout=120
            )
            return output.exists()
        except subprocess.TimeoutExpired:
            return False

    def build_concat_file(self, temp_dir: Path) -> Path:
        """Bouw FFmpeg concat demuxer bestand."""
        concat_file = temp_dir / "concat.txt"
        
        with open(concat_file, "w") as f:
            huidige_tijd = 0.0
            
            for idx, track in enumerate(self.tracks):
                # Audio segment
                audio_file = temp_dir / f"{idx:02d}_audio.m4a"
                video_file = temp_dir / f"{idx:02d}_video.mp4"
                segment_file = temp_dir / f"{idx:02d}_segment.mp4"
                
                # Maak video van afbeelding
                if self.afbeelding_pad:
                    if not self._create_afbeelding_video(self.afbeelding_pad, track.duur, video_file):
                        raise RuntimeError(f"Kon geen video maken voor '{track.titel}'")
                else:
                    # Fallback: stille audio alleen
                    if not self._create_silent_audio(track.duur, audio_file):
                        raise RuntimeError(f"Kon geen geluid maken voor '{track.titel}'")
                
                # Voeg toe aan concat file
                if self.afbeelding_pad:
                    f.write(f"file '{video_file.absolute()}'\n")
                
                huidige_tijd += track.duur
        
        return concat_file

    def maak_video(self) -> bool:
        """Maak de finale video door alle tracks te concateneren."""
        if not self.tracks:
            print("❌ Geen tracks geladen.")
            return False
        
        # Creëer temp directory
        temp_dir = Path(self.output_bestand.parent) / ".temp_audio_video"
        temp_dir.mkdir(exist_ok=True)
        
        try:
            print("\n📝 Voorbereiding: audio bestanden en afbeelding...")
            
            # Creëer FFmpeg demuxer file met alle segmenten
            audio_files = []
            
            for idx, track in enumerate(self.tracks):
                print(f"  → {track.nummer:02d}. {track.titel}...")
                
                # Zet audio direct op juiste plek
                audio_files.append(str(track.bestandspad))
            
            # Combineer audio bestanden
            print("\n🎵 Combineer audiobestanden...")
            combined_audio = temp_dir / "combined.m4a"
            self._concat_audio_files(audio_files, combined_audio)
            
            # Creëer video
            if self.afbeelding_pad:
                print("🖼  Creëer video met afbeelding...")
                self._create_video_with_image(combined_audio, self.afbeelding_pad)
            else:
                print("🎬 Creëer video zonder afbeelding...")
                self._create_video_audio_only(combined_audio)
            
            print(f"✓ Video succesvol gemaakt: {self.output_bestand}")
            return True
        
        except Exception as e:
            print(f"❌ Fout bij video creatie: {e}")
            return False
        
        finally:
            # Cleanup temp files
            self._cleanup_temp_dir(temp_dir)

    def _concat_audio_files(self, audio_files: List[str], output: Path) -> None:
        """Concateneer audio bestanden."""
        concat_file = output.parent / "audio_concat.txt"
        
        with open(concat_file, "w") as f:
            for audio_file in audio_files:
                f.write(f"file '{Path(audio_file).absolute()}'\n")
        
        subprocess.run(
            ["ffmpeg", "-f", "concat", "-safe", "0", "-i", str(concat_file),
             "-c", "copy", str(output), "-y"],
            capture_output=True,
            timeout=600
        )
        
        concat_file.unlink()

    def _create_video_with_image(self, audio: Path, image: Path) -> None:
        """Creëer video door audio en afbeelding te combineren."""
        # Haal audio duur op
        duur = self._get_audio_duration(audio)
        if not duur:
            raise RuntimeError("Kon audio duur niet bepalen")
        
        # Maak video van afbeelding
        resolutie_str = self.resolutie_mapping.get(self.resolutie, "1920:1080")
        
        subprocess.run(
            ["ffmpeg", "-loop", "1", "-i", str(image),
             "-i", str(audio),
             "-c:v", "libx264", "-c:a", "aac",
             "-pix_fmt", "yuv420p",
             "-vf", f"scale={resolutie_str}:force_original_aspect_ratio=decrease,"
                    f"pad={resolutie_str}:(ow-iw)/2:(oh-ih)/2:color=black",
             "-t", str(duur),
             "-shortest",
             str(self.output_bestand), "-y"],
            capture_output=True,
            timeout=600
        )

    def _create_video_audio_only(self, audio: Path) -> None:
        """Creëer video met zwart scherm."""
        # Haal audio duur op
        duur = self._get_audio_duration(audio)
        if not duur:
            raise RuntimeError("Kon audio duur niet bepalen")
        
        resolutie_str = self.resolutie_mapping.get(self.resolutie, "1920:1080")
        
        subprocess.run(
            ["ffmpeg", "-f", "lavfi", "-i", f"color=c=black:s={resolutie_str}:d={duur}",
             "-i", str(audio),
             "-c:v", "libx264", "-c:a", "aac",
             "-pix_fmt", "yuv420p",
             "-t", str(duur),
             str(self.output_bestand), "-y"],
            capture_output=True,
            timeout=600
        )

    @staticmethod
    def _cleanup_temp_dir(temp_dir: Path) -> None:
        """Verwijder temp directory."""
        try:
            import shutil
            if temp_dir.exists():
                shutil.rmtree(temp_dir)
        except Exception:
            pass

    def maak_youtube_beschrijving(self, output_bestand: Optional[str] = None) -> str:
        """Genereer YouTube beschrijving met timestamps."""
        if not self.tracks:
            return ""
        
        beschrijving_lines = []
        huidige_seconden = 0
        
        # Header
        beschrijving_lines.append("🎵 TRACKLIST\n")
        
        for track in self.tracks:
            # Zet tijd om naar HH:MM:SS
            uren = int(huidige_seconden // 3600)
            minuten = int((huidige_seconden % 3600) // 60)
            seconden = int(huidige_seconden % 60)
            
            # YouTube format: 0:00 of 1:23:45
            if uren > 0:
                timestamp = f"{uren}:{minuten:02d}:{seconden:02d}"
            else:
                timestamp = f"{minuten}:{seconden:02d}"
            
            beschrijving_lines.append(f"{timestamp} - {track.nummer:02d}. {track.titel}")
            huidige_seconden += track.duur
        
        beschrijving = "\n".join(beschrijving_lines)
        
        # Schrijf naar bestand
        if output_bestand:
            output_path = Path(output_bestand)
        else:
            output_path = self.output_bestand.with_suffix(".txt")
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(beschrijving)
        
        print(f"\n✓ YouTube beschrijving geschreven naar: {output_path}")
        return beschrijving

    def run(self) -> bool:
        """Voer het volledige conversieproces uit."""
        print("🎬 Audio naar YouTube Video Converter\n")
        print(f"Invoer: {self.invoer_dir}")
        if self.afbeelding_pad:
            print(f"Afbeelding: {self.afbeelding_pad}")
        print(f"Output: {self.output_bestand}")
        print(f"Resolutie: {self.resolutie}\n")
        
        if not self.valideer_invoer():
            return False
        
        if not self.laad_tracks():
            return False
        
        print()
        if not self.maak_video():
            return False
        
        self.maak_youtube_beschrijving()
        
        print("\n✅ Conversie voltooid!")
        return True


def main():
    """Main functie voor CLI gebruik."""
    if len(sys.argv) < 2:
        print("Gebruik: python audio_to_youtube_video.py <invoer_dir> [afbeelding_pad] [output.mp4] [resolutie]")
        print("\nVoorbeelden:")
        print("  python audio_to_youtube_video.py ./audio_bestanden")
        print("  python audio_to_youtube_video.py ./audio cover.jpg output.mp4")
        print("  python audio_to_youtube_video.py ./audio cover.jpg output.mp4 1080p")
        print("\nResoluties: 720p, 1080p, 1440p (standaard: 1080p)")
        sys.exit(1)
    
    invoer_dir = sys.argv[1]
    afbeelding_pad = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].endswith(".mp4") else None
    output_bestand = sys.argv[3] if len(sys.argv) > 3 else "output.mp4"
    
    # Zorg dat output .mp4 is
    if not output_bestand.endswith(".mp4"):
        output_bestand = sys.argv[2]
        afbeelding_pad = None
    
    resolutie = sys.argv[4] if len(sys.argv) > 4 else "1080p"
    
    converter = AudioToYouTubeConverter(invoer_dir, afbeelding_pad, output_bestand, resolutie)
    success = converter.run()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
