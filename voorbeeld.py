#!/usr/bin/env python3
"""
Voorbeeld: Hoe het Audio naar YouTube Video script te gebruiken
"""

from audio_to_youtube_video import AudioToYouTubeConverter

# Voorbeeld 1: Eenvoudige conversie met afbeelding
def voorbeeld_met_afbeelding():
    """Conversie met cover afbeelding."""
    converter = AudioToYouTubeConverter(
        invoer_dir="./audio_bestanden",
        afbeelding_pad="cover.jpg",
        output_bestand="mijn_video.mp4",
        resolutie="1080p"
    )
    converter.run()


# Voorbeeld 2: Zonder afbeelding (zwart scherm)
def voorbeeld_zonder_afbeelding():
    """Conversie met zwart scherm."""
    converter = AudioToYouTubeConverter(
        invoer_dir="./audio_bestanden",
        output_bestand="dj_mix.mp4",
        resolutie="720p"
    )
    converter.run()


# Voorbeeld 3: Hoge resolutie
def voorbeeld_4k():
    """Conversie in hoge resolutie (1440p)."""
    converter = AudioToYouTubeConverter(
        invoer_dir="./album_tracks",
        afbeelding_pad="album_art.png",
        output_bestand="album_4k.mp4",
        resolutie="1440p"
    )
    converter.run()


# Voorbeeld 4: Programmatisch gebruik
def voorbeeld_programmatisch():
    """Volledig programmatisch voorbeeld met error handling."""
    converter = AudioToYouTubeConverter(
        invoer_dir="./podcast",
        afbeelding_pad="podcast_cover.jpg",
        output_bestand="episode_01.mp4"
    )
    
    # Valideer invoer
    if not converter.valideer_invoer():
        print("Invoer validatie mislukt!")
        return
    
    # Laad tracks
    if not converter.laad_tracks():
        print("Kon tracks niet laden!")
        return
    
    # Maak video
    if not converter.maak_video():
        print("Video creatie mislukt!")
        return
    
    # Genereer YouTube beschrijving
    beschrijving = converter.maak_youtube_beschrijving()
    
    # Gebruik de beschrijving
    print("\n📝 YouTube Beschrijving:")
    print(beschrijving)


if __name__ == "__main__":
    # Voer voorbeeld 1 uit (aanpassen naar uw situatie)
    print("Audio naar YouTube Video - Voorbeelden\n")
    
    try:
        # Kies welk voorbeeld je wilt uitvoeren:
        voorbeeld_met_afbeelding()
        
        # Of probeer dit:
        # voorbeeld_zonder_afbeelding()
        
    except Exception as e:
        print(f"Fout: {e}")
