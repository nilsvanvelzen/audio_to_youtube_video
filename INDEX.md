# 🎵 Audio naar YouTube Video Converter

## 📦 Project Overzicht

Dit is een compleet Python project voor het omzetten van m4a audiobestanden naar YouTube-video's met optionele afbeelding en automatisch gegenereerde beschrijving met timestamps.

---

## 📂 Bestanden

### Core Scripts

| Bestand | Grootte | Doel |
|---------|---------|------|
| **audio_to_youtube_video.py** | 404 regels | Hoofd Python module met AudioToYouTubeConverter klasse |
| **interactive_menu.py** | 311 regels | Interactief menu voor gebruiksvriendelijk gebruik |
| **voorbeeld.py** | 87 regels | Programmatische voorbeelden |
| **setup_test.py** | 132 regels | Test omgeving setup |

### Documentatie

| Bestand | Doel |
|---------|------|
| **README.md** | Uitgebreide documentatie en referentie |
| **QUICK_START.md** | Snelle start gids (5 minuten) |
| **INDEX.md** | Dit bestand |

---

## 🚀 Snel Begin

### Installatie

```bash
# Zorg voor FFmpeg
brew install ffmpeg  # macOS
sudo apt install ffmpeg  # Linux

# Scripts zijn gereed (geen dependencies nodig)
```

### Basisgebruik (3 stappen)

```bash
# 1. Organiseer je audiobestanden
mkdir mijn_audio
mv *.m4a mijn_audio/

# 2. Voer conversie uit
python interactive_menu.py

# 3. Upload naar YouTube
# - Upload mijn_audio/output.mp4
# - Plak beschrijving van mijn_audio/output.txt
```

---

## 🎯 Gebruik Scenario's

### Scenario 1: DJ Mix Album
```bash
python audio_to_youtube_video.py ./dj_tracks cover.jpg album.mp4 1080p
```

### Scenario 2: Podcast Afleveringen
```bash
python interactive_menu.py
# Kies: Batch conversie
# Voer root directory in
# Automatisch alle episodes convertir
```

### Scenario 3: Programmatisch in je app
```python
from audio_to_youtube_video import AudioToYouTubeConverter

converter = AudioToYouTubeConverter(
    invoer_dir="./tracks",
    afbeelding_pad="cover.jpg",
    output_bestand="release.mp4"
)
converter.run()
```

---

## 📋 Bestandsnaam Format

**BELANGRIJK:** Audiobestanden moeten dit format volgen:

```
<nummer>-<titel>.m4a
```

### Voorbeelden
✓ `01-intro.m4a`
✓ `02-mijn-liedje.m4a`
✓ `03-feat-artist-name.m4a`
✗ `intro-01.m4a` (fout)

---

## 🎬 Functies

### Audio Processing
- ✅ Combineer meerdere m4a bestanden
- ✅ Automatische duur detectie
- ✅ Flawless concatenatie

### Video Output
- ✅ 3 resoluties (720p, 1080p, 1440p)
- ✅ Optionele achtergrondafbeelding
- ✅ Zwart scherm fallback
- ✅ Professionele video codec (H.264)

### YouTube Integration
- ✅ Automatische timestamps
- ✅ YouTube-formaat beschrijving
- ✅ Tracknummers en titels
- ✅ Klaar voor upload

### User Experience
- ✅ Interactief menu
- ✅ Batch processing
- ✅ Foutafhandeling
- ✅ Progressbar feedback

---

## 🛠️ Technische Details

### Vereisten
- Python 3.7+
- FFmpeg + FFprobe
- Geen externe Python packages

### Resolutie Mapping
| Resolutie | Dimensies | Gebruik |
|-----------|-----------|---------|
| 720p | 1280×720 | Web, snelle upload |
| 1080p | 1920×1080 | Standaard, YouTube recommended |
| 1440p | 2560×1440 | Premium, 2K |

### Ondersteunde Formaten
- **Audio input:** m4a (MP4 audio)
- **Image input:** JPG, PNG, GIF, BMP
- **Video output:** MP4 (H.264 video, AAC audio)

---

## 📊 Prestatie

Typische verwerkingstijden (op moderne Mac/Linux):

| Audio Duur | Tijd (1080p) | Tijd (720p) |
|-----------|---|---|
| 10 minuten | 2-3 min | 1-2 min |
| 30 minuten | 5-10 min | 3-5 min |
| 1 uur | 15-30 min | 10-20 min |

**Tip:** Voor lange content, gebruik 720p voor snellere verwerking.

---

## 🧪 Testing

Wil je eerst testen?

```bash
# Genereer test audiobestanden
python setup_test.py

# Dit maakt test_audio/ directory met voorbeelden
# Dan kan je converteren:
python audio_to_youtube_video.py ./test_audio

# Cleanup test files:
python setup_test.py cleanup
```

---

## 🎓 Voorbeelden

### Voorbeeld 1: Eenvoudige conversie
```bash
python audio_to_youtube_video.py ./audio cover.jpg video.mp4
```

### Voorbeeld 2: Hoge resolutie
```bash
python audio_to_youtube_video.py ./audio cover.jpg video.mp4 1440p
```

### Voorbeeld 3: Batch conversie
```python
from pathlib import Path
from audio_to_youtube_video import AudioToYouTubeConverter

for album_dir in Path("./albums").iterdir():
    if album_dir.is_dir():
        converter = AudioToYouTubeConverter(
            invoer_dir=str(album_dir),
            afbeelding_pad=str(album_dir / "cover.jpg"),
            output_bestand=f"{album_dir.name}.mp4"
        )
        converter.run()
```

---

## 🐛 Troubleshooting

### "ffmpeg: command not found"
```bash
# Install FFmpeg:
brew install ffmpeg  # macOS
sudo apt install ffmpeg  # Linux
```

### "Geen m4a bestanden gevonden"
- Check map pad (mag relatief of absoluut zijn)
- Zorg dat bestanden eindigen op `.m4a`
- Controleer bestandsnaam format: `<nummer>-<titel>.m4a`

### "Kon duur niet bepalen"
- FFmpeg werkt mogelijk niet
- Probeer handmatig: `ffprobe -v error -show_entries format=duration file.m4a`

### Video is zwart/geen afbeelding
- Check of afbeeldingspad klopt
- Zorg dat afbeelding niet corrupt is
- Probeer andere afbeelding of verwijder parameter

---

## 📖 Documentatie

### Voor Beginners
👉 Start met **QUICK_START.md** (5 minuten)

### Voor Gebruikers
👉 Zie **README.md** voor uitgebreide gids

### Voor Developers
👉 Zie docstrings in `audio_to_youtube_video.py`

---

## 🎯 Workflow

```
1. Voorbereiding
   ├── Audiobestanden verzamelen
   ├── Bestandsnamen aanpassen (01-title.m4a)
   └── Cover afbeelding selecteren (optioneel)

2. Conversie
   ├── Script starten
   ├── Invoer valideren
   ├── Video genereren (5-30 min)
   └── Beschrijving genereren (instant)

3. YouTube
   ├── Video uploaden
   ├── Beschrijving kopiëren
   ├── Thumbnail instellen
   └── Publiceren
```

---

## 💡 Tips & Tricks

### YouTube Optimization
```
- Upload in 1080p+ resolutie
- Zet cover als thumbnail
- Voeg timestamps in beschrijving
- Schrijf goeie titel & keywords
```

### Performance Optimization
```
- Gebruik 720p voor lange videos
- Zorg dat audio bestanden MP4/AAC zijn
- Plaats audio en script op snelle SSD
- Sluit andere apps af
```

### Quality Optimization
```
- Zorg voor high-quality source audio
- Gebruik groot, scherpafbeelding
- Test met kleine sample eerst
- Monitor output bestandsgrootte
```

---

## 🔧 Configuratie

### Output Bestandsgrootte beperken
In `audio_to_youtube_video.py` regel ~200, wijzig CRF waarde:
```python
"-crf", "28"  # Lager = betere kwaliteit, grotere file (18-28 standaard)
```

### Audio Bitrate aanpassen
Voeg aan videocreatie commando toe:
```python
"-b:a", "192k"  # Audio bitrate (standaard 128k)
```

---

## 📝 Project Info

- **Versie:** 1.0
- **Python:** 3.7+
- **Dependencies:** FFmpeg system binary (geen Python packages)
- **License:** MIT (vrij te gebruiken)
- **Auteur:** Copilot Audio Converter

---

## 🤝 Ondersteuning

**Heb je vragen?**

1. Lees **QUICK_START.md** (snelle start)
2. Controleer **README.md** (troubleshooting section)
3. Bekijk **voorbeeld.py** (code voorbeelden)
4. Controleer docstrings in `audio_to_youtube_video.py`

**Veel succes met je YouTube uploads! 🎵🎬**

---

## 📞 Handige Commando's

```bash
# Help tonen
python audio_to_youtube_video.py

# Test setup
python setup_test.py

# Interactief menu
python interactive_menu.py

# Programmatisch
python voorbeeld.py

# FFmpeg help
ffmpeg -h full
```

---

Klaar om te beginnen? Open **QUICK_START.md** nu! 🚀
