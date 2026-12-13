#!/usr/bin/env python3
"""
Test en demo script voor de Audio naar YouTube Video Converter
Genereert voorbeeld audio bestanden voor testing
"""

import os
import sys
from pathlib import Path
import subprocess
from datetime import timedelta


def maak_test_audio(bestandspad: Path, duur_seconden: int = 30) -> bool:
    """Maak een test audiobestand met gegeven duur."""
    try:
        # Maak stille audio
        subprocess.run(
            ["ffmpeg", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono",
             "-t", str(duur_seconden), "-q:a", "9", "-acodec", "libmp3lame",
             str(bestandspad), "-y"],
            capture_output=True,
            timeout=30
        )
        return bestandspad.exists()
    except subprocess.TimeoutExpired:
        return False


def maak_test_afbeelding(bestandspad: Path) -> bool:
    """Maak een eenvoudige test afbeelding."""
    try:
        # Maak zwart 1920x1080 afbeelding met kleurlabel
        subprocess.run(
            ["ffmpeg", "-f", "lavfi", "-i", "color=c=black:s=1920x1080:d=1",
             "-frames:v", "1", str(bestandspad), "-y"],
            capture_output=True,
            timeout=10
        )
        return bestandspad.exists()
    except subprocess.TimeoutExpired:
        return False


def setup_test_environment(test_dir: str = "./test_audio") -> bool:
    """Zet test omgeving op."""
    test_path = Path(test_dir)
    test_path.mkdir(exist_ok=True)
    
    print("📁 Test directory aangemaakt:", test_path)
    
    # Maak test audiobestanden
    test_bestanden = [
        ("01-intro.m4a", 10),
        ("02-eerste-liedje.m4a", 15),
        ("03-tweede-liedje.m4a", 12),
    ]
    
    print("\n🎵 Maak test audiobestanden...\n")
    for bestandsnaam, duur in test_bestanden:
        bestandspad = test_path / bestandsnaam
        print(f"  → {bestandsnaam} ({duur}s)...", end=" ", flush=True)
        
        if maak_test_audio(bestandspad, duur):
            size_mb = bestandspad.stat().st_size / (1024 * 1024)
            print(f"✓ ({size_mb:.1f} MB)")
        else:
            print("❌")
            return False
    
    # Maak test afbeelding
    print("\n🖼  Maak test afbeelding...")
    afbeelding_pad = test_path / "cover.jpg"
    print(f"  → cover.jpg...", end=" ", flush=True)
    
    if maak_test_afbeelding(afbeelding_pad):
        print("✓")
    else:
        print("❌")
        return False
    
    print("\n✅ Test omgeving klaar!\n")
    
    # Print instructies
    print("INSTRUCTIES:")
    print(f"1. Test met afbeelding:")
    print(f"   python audio_to_youtube_video.py {test_dir} {afbeelding_pad} test_output.mp4")
    print()
    print(f"2. Test zonder afbeelding:")
    print(f"   python audio_to_youtube_video.py {test_dir} test_output.mp4")
    print()
    print(f"3. Met interactief menu:")
    print(f"   python interactive_menu.py")
    print()
    
    return True


def cleanup_test_environment(test_dir: str = "./test_audio") -> None:
    """Verwijder test omgeving."""
    import shutil
    test_path = Path(test_dir)
    
    if test_path.exists():
        shutil.rmtree(test_path)
        print(f"✓ Test directory verwijderd: {test_path}")


def main():
    """Hoofdfunctie."""
    if len(sys.argv) > 1:
        if sys.argv[1] == "cleanup":
            cleanup_test_environment()
            return
        elif sys.argv[1] == "setup":
            setup_test_environment()
            return
        else:
            print(f"Test directory: {sys.argv[1]}")
            setup_test_environment(sys.argv[1])
            return
    
    # Standaard: setup
    if setup_test_environment():
        sys.exit(0)
    else:
        print("\n❌ Setup mislukt. Zorg dat FFmpeg geïnstalleerd is.")
        sys.exit(1)


if __name__ == "__main__":
    main()
