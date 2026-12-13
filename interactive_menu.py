#!/usr/bin/env python3
"""
Geavanceerde versie met CLI menu en extra features
"""

import os
import sys
from pathlib import Path
from audio_to_youtube_video import AudioToYouTubeConverter


def print_header():
    """Print programma header."""
    print("\n" + "="*60)
    print("🎵 AUDIO NAAR YOUTUBE VIDEO CONVERTER 🎬".center(60))
    print("="*60 + "\n")


def print_menu():
    """Print hoofdmenu."""
    print("Kies een optie:")
    print("1. Eenvoudige conversie (audio + afbeelding)")
    print("2. Conversie zonder afbeelding (zwart scherm)")
    print("3. Aangepaste instellingen")
    print("4. Batch conversie (meerdere directories)")
    print("5. Hulp")
    print("0. Afsluiten")
    print()


def vraag_invoer_dir() -> Path:
    """Vraag gebruiker om invoer directory."""
    while True:
        path_str = input("📁 Voer het pad naar de audio directory in: ").strip()
        path = Path(path_str)
        
        if not path.exists():
            print(f"❌ Directory '{path}' bestaat niet. Probeer opnieuw.\n")
            continue
        
        m4a_bestanden = list(path.glob("*.m4a"))
        if not m4a_bestanden:
            print(f"⚠  Geen m4a bestanden gevonden in '{path}'.\n")
            continue
        
        print(f"✓ Gevonden: {len(m4a_bestanden)} audiobestanden\n")
        return path


def vraag_afbeelding() -> Path:
    """Vraag gebruiker om optionele afbeelding."""
    keuze = input("🖼  Wil se een achtergrondafbeelding gebruiken? (j/n): ").strip().lower()
    
    if keuze != 'j':
        return None
    
    while True:
        path_str = input("📁 Voer het pad naar de afbeelding in: ").strip()
        path = Path(path_str)
        
        if not path.exists():
            print(f"❌ Bestand '{path}' bestaat niet. Probeer opnieuw.\n")
            continue
        
        return path


def vraag_output_bestand() -> str:
    """Vraag gebruiker om output bestandsnaam."""
    standaard = "output.mp4"
    keuze = input(f"🎬 Output bestandsnaam [{standaard}]: ").strip()
    return keuze if keuze else standaard


def vraag_resolutie() -> str:
    """Vraag gebruiker om video resolutie."""
    print("\nResoluties:")
    print("1. 720p (HD)")
    print("2. 1080p (Full HD) [standaard]")
    print("3. 1440p (2K)")
    
    keuze = input("\nKies resolutie [2]: ").strip()
    
    mapping = {
        "1": "720p",
        "2": "1080p",
        "3": "1440p",
        "": "1080p"
    }
    
    return mapping.get(keuze, "1080p")


def eenvoudige_conversie():
    """Optie 1: Eenvoudige conversie."""
    print("\n--- EENVOUDIGE CONVERSIE ---\n")
    
    invoer_dir = vraag_invoer_dir()
    afbeelding_pad = vraag_afbeelding()
    output_bestand = vraag_output_bestand()
    resolutie = vraag_resolutie()
    
    converter = AudioToYouTubeConverter(
        invoer_dir=str(invoer_dir),
        afbeelding_pad=str(afbeelding_pad) if afbeelding_pad else None,
        output_bestand=output_bestand,
        resolutie=resolutie
    )
    
    converter.run()
    
    print(f"\n✅ Klaar! Video: {output_bestand}")
    input("\nDruk op Enter om verder te gaan...")


def conversie_zonder_afbeelding():
    """Optie 2: Conversie zonder afbeelding."""
    print("\n--- CONVERSIE ZONDER AFBEELDING ---\n")
    
    invoer_dir = vraag_invoer_dir()
    output_bestand = vraag_output_bestand()
    resolutie = vraag_resolutie()
    
    converter = AudioToYouTubeConverter(
        invoer_dir=str(invoer_dir),
        output_bestand=output_bestand,
        resolutie=resolutie
    )
    
    converter.run()
    
    print(f"\n✅ Klaar! Video: {output_bestand}")
    input("\nDruk op Enter om verder te gaan...")


def aangepaste_instellingen():
    """Optie 3: Aangepaste instellingen."""
    print("\n--- AANGEPASTE INSTELLINGEN ---\n")
    
    invoer_dir = vraag_invoer_dir()
    
    print("\nAfbeelding:")
    afbeelding_pad = vraag_afbeelding()
    
    print("\nOutput:")
    output_bestand = vraag_output_bestand()
    
    resolutie = vraag_resolutie()
    
    # Vraag naar output beschrijving bestand
    beschrijving_bestand = input("\n📄 Beschrijving bestandsnaam [<output>.txt]: ").strip()
    if not beschrijving_bestand:
        beschrijving_bestand = Path(output_bestand).with_suffix(".txt")
    
    converter = AudioToYouTubeConverter(
        invoer_dir=str(invoer_dir),
        afbeelding_pad=str(afbeelding_pad) if afbeelding_pad else None,
        output_bestand=output_bestand,
        resolutie=resolutie
    )
    
    converter.run()
    converter.maak_youtube_beschrijving(beschrijving_bestand)
    
    print(f"\n✅ Klaar!")
    print(f"   Video: {output_bestand}")
    print(f"   Beschrijving: {beschrijving_bestand}")
    input("\nDruk op Enter om verder te gaan...")


def batch_conversie():
    """Optie 4: Batch conversie."""
    print("\n--- BATCH CONVERSIE ---\n")
    
    root_dir = Path(input("📁 Voer het root directory in (bevat subdirectories met audio): ").strip())
    
    if not root_dir.exists():
        print(f"❌ Directory '{root_dir}' bestaat niet.")
        input("\nDruk op Enter om verder te gaan...")
        return
    
    # Vind subdirectories met m4a bestanden
    subdirs = []
    for subdir in root_dir.iterdir():
        if subdir.is_dir() and list(subdir.glob("*.m4a")):
            subdirs.append(subdir)
    
    if not subdirs:
        print("❌ Geen subdirectories met m4a bestanden gevonden.")
        input("\nDruk op Enter om verder te gaan...")
        return
    
    print(f"\n✓ Gevonden {len(subdirs)} directories met audio:")
    for i, subdir in enumerate(subdirs, 1):
        m4a_count = len(list(subdir.glob("*.m4a")))
        print(f"  {i}. {subdir.name} ({m4a_count} bestanden)")
    
    afbeelding_pad = vraag_afbeelding()
    resolutie = vraag_resolutie()
    
    output_dir = Path(input("\n📁 Output directory voor video's: ").strip())
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\n🔄 Start batch conversie van {len(subdirs)} directories...\n")
    
    succesful = 0
    failed = 0
    
    for i, subdir in enumerate(subdirs, 1):
        print(f"[{i}/{len(subdirs)}] Verwerking: {subdir.name}...")
        
        output_bestand = output_dir / f"{subdir.name}.mp4"
        
        converter = AudioToYouTubeConverter(
            invoer_dir=str(subdir),
            afbeelding_pad=str(afbeelding_pad) if afbeelding_pad else None,
            output_bestand=str(output_bestand),
            resolutie=resolutie
        )
        
        if converter.run():
            succesful += 1
            converter.maak_youtube_beschrijving(output_dir / f"{subdir.name}.txt")
        else:
            failed += 1
    
    print(f"\n✅ Batch conversie voltooid!")
    print(f"   Succesvol: {succesful}")
    print(f"   Mislukt: {failed}")
    input("\nDruk op Enter om verder te gaan...")


def toon_hulp():
    """Optie 5: Hulp."""
    print("\n--- HULP ---\n")
    
    hulp_text = """
BESTANDSNAAM FORMAT:
De m4a bestanden moeten het volgende format hebben:
  <nummer>-<titel>.m4a
  
Voorbeelden:
  01-intro.m4a
  02-mijn-liedje.m4a
  03-feat-artist.m4a

AFBEELDING:
Ondersteunde formaten: JPG, PNG, GIF, BMP
De afbeelding wordt automatisch gecentreerd met zwarte randen.

OUTPUT:
- Video bestand (MP4)
  Klaar voor YouTube upload
- Beschrijving bestand (TXT)
  YouTube beschrijving met automatische timestamps
  
RESOLUTIES:
- 720p: HD, kleinere bestandsgrootte, sneller
- 1080p: Full HD, standaard
- 1440p: 2K, grote bestandsgrootte, traag

TIPS:
1. Zet alle audio bestanden in één directory
2. Volg het bestandsnaam format exact
3. Gebruik een afbeelding met juiste verhouding (vierkant of breed)
4. Start met 1080p resolutie
5. Voor lange videos (>1 uur), probeer 720p voor sneller resultaat

CONTACT:
Voor bugs of vragen, controleer de README.md bestand
"""
    
    print(hulp_text)
    input("\nDruk op Enter om verder te gaan...")


def main():
    """Hoofdfunctie."""
    while True:
        print_header()
        print_menu()
        
        keuze = input("Keuze: ").strip()
        
        if keuze == "1":
            eenvoudige_conversie()
        elif keuze == "2":
            conversie_zonder_afbeelding()
        elif keuze == "3":
            aangepaste_instellingen()
        elif keuze == "4":
            batch_conversie()
        elif keuze == "5":
            toon_hulp()
        elif keuze == "0":
            print("\n👋 Tot ziens!\n")
            break
        else:
            print("\n❌ Ongeldige keuze. Probeer opnieuw.\n")
            input("Druk op Enter om verder te gaan...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Programma onderbroken. Tot ziens!\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fout: {e}\n")
        sys.exit(1)
