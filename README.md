# Audio naar YouTube Video Converter

Een Python programma dat m4a audiobestanden omzet naar een YouTube-video met optionele afbeelding en automatisch gegenereerde beschrijving met timestamps.

## Functies

✨ **Hoofd features:**
- Combineert meerdere m4a audiobestanden in één video
- Ondersteunt optionele achtergrondafbeelding (automatisch schaald naar juiste resolutie)
- Genereert YouTube beschrijving met automatische timestamps
- Ondersteunt meerdere resoluties (720p, 1080p, 1440p)
- Automatische parsing van bestandsnamen in format `<nummer>-<titel>.m4a`
- Foutafhandeling en validatie

## Vereisten

### Systeem vereisten
- Python 3.7+
- FFmpeg en FFprobe geïnstalleerd

#### Installatie FFmpeg:
**macOS (Homebrew):**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install ffmpeg
```

**Windows:**
Download van https://ffmpeg.org/download.html of gebruik:
```bash
choco install ffmpeg
```

## Installatie

```bash
# Clone of download het script
git clone <repo>

# Geen externe Python packages nodig (gebruikt alleen standaard library)
```

## Gebruik

### Basis gebruik

```bash
python audio_to_youtube_video.py <invoer_directory>
```

**Voorbeeld:**
```bash
python audio_to_youtube_video.py ./mijn_audio
```

Dit maakt een video `output.mp4` in 1080p resolutie met zwart scherm.

### Met achtergrondafbeelding

```bash
python audio_to_youtube_video.py <invoer_directory> <afbeelding.jpg>
```

**Voorbeeld:**
```bash
python audio_to_youtube_video.py ./mijn_audio cover.jpg
```

Dit maakt een video met je cover afbeelding.

### Custom output bestand

```bash
python audio_to_youtube_video.py <invoer_directory> <afbeelding.jpg> <output.mp4>
```

**Voorbeeld:**
```bash
python audio_to_youtube_video.py ./mijn_audio cover.jpg mijn_nummer.mp4
```

### Custom resolutie

```bash
python audio_to_youtube_video.py <invoer_directory> <afbeelding.jpg> <output.mp4> <resolutie>
```

**Voorbeeld:**
```bash
python audio_to_youtube_video.py ./mijn_audio cover.jpg output.mp4 1440p
```

**Beschikbare resoluties:** `720p`, `1080p`, `1440p`

## Bestandsformaat

### Audio bestanden
Bestanden moeten de volgende naam hebben:

```
<nummer>-<titel>.m4a
```

**Voorbeelden:**
- `01-intro.m4a`
- `02-eerste-nummer.m4a`
- `03-duet.m4a`

**Ondersteunde formaten:**
- Nummers kunnen 1 of meer digits zijn: `1-`, `01-`, `001-`
- Separators: `-`, `.`, `_` of spatie
- Titel kan spaties en speciale tekens bevatten
- Bestandsnamen met een apostrof worden ondersteund; regelafbrekingen niet
- Bestanden worden alfabetisch verwerkt

### Afbeelding
- Ondersteunde formaten: JPG, PNG, GIF, BMP
- Resolutie: Geen minimum, schaal automatisch
- De afbeelding wordt automatisch gecentreerd met zwarte randen

## Output

Het programma genereert:

1. **Video bestand** (standaard: `output.mp4`)
   - Video met audio en afbeelding/zwart scherm
   - Juiste resolutie en codec
   - Klaar voor YouTube upload

2. **Beschrijving bestand** (standaard: `output.txt`)
   - YouTube beschrijving format
   - Automatische timestamps
   - Nummers en titels

3. **FFmpeg-logbestand** (standaard: `output.ffmpeg.log`)
   - Uitgevoerde FFmpeg-commando's, ook getoond in de terminal
   - Nieuwe commando's worden aan het bestaande logbestand toegevoegd
   - FFmpeg-fouten worden in de terminal gemeld

4. **Samengevoegde audio** (`.temp_audio_video/combined.m4a` naast de video)
   - Blijft bewaard, ook als het maken van de video mislukt
   - Wordt overschreven bij een volgende conversie naar dezelfde map

### Voorbeeld output beschrijving

```
🎵 TRACKLIST

0:00 - 01. Intro
1:23 - 02. Eerste Nummer
3:45 - 03. Duet
5:30 - 04. Finale
```

## Voorbeelden

### Voorbeeld 1: Eenvoudige conversie

Mapstructuur:
```
mijn_project/
├── audio/
│   ├── 01-intro.m4a
│   ├── 02-liedje.m4a
│   └── 03-outro.m4a
├── cover.jpg
└── audio_to_youtube_video.py
```

Commando:
```bash
python audio_to_youtube_video.py ./audio cover.jpg video.mp4 1080p
```

Output:
```
video.mp4          # YouTube video (1920x1080)
video.txt          # YouTube beschrijving met timestamps
video.ffmpeg.log   # Uitgevoerde FFmpeg-commando's
```

### Voorbeeld 2: DJ mix zonder afbeelding

```bash
python audio_to_youtube_video.py ./dj_tracks output.mp4
```

Dit maakt een video met zwart scherm.

### Voorbeeld 3: Compilatie album

```bash
mkdir album_video
cd album_video
cp ../audio_files/*.m4a .
cp ../artwork/cover.jpg .
python audio_to_youtube_video.py . cover.jpg album.mp4 1440p
```

## Problemen oplossen

### "Geen m4a bestanden gevonden"
- Zorg dat bestanden eindigen op `.m4a`
- Controleer of bestanden in de juiste directory staan
- Bestanden moeten het format `<nummer>-<titel>.m4a` volgen

### "Kon duur niet bepalen"
- FFprobe werkt mogelijk niet correct
- Controleer of het audiobestand geldig is
- Probeer het bestand handmatig af te spelen

### "ffmpeg not found"
- FFmpeg is niet geïnstalleerd
- Voer installatiestappen bovenaan uit
- Controleer PATH environment variable

### Video is zwart
- Afbeelding werd niet gevonden/laden
- Controleer bestandspad (moet absoluut of relatief werken)
- Probeer andere afbeelding of verwijder parameter

### Video is klein/verkeerd gecentreerd
- Resolutie klopt niet
- Controleer of afbeelding juist formaat heeft
- Probeer andere resolutie

## Performance

Verwachte tijden (op moderne computer):
- **5 minuten audio**: ~1-2 minuten conversie
- **30 minuten audio**: ~5-10 minuten conversie
- **1 uur audio**: ~15-30 minuten conversie

Dit hangt af van:
- CPU snelheid
- Video codec (x264 is traag maar goed)
- Resolutie (hogere = langzamer)

## Licentie

MIT License - Vrij te gebruiken

## Auteur

Copilot Audio Converter
