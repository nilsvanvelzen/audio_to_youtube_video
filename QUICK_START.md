# QUICK START GIDS

## ⚡ Snelle Start (5 minuten)

### 1️⃣ Vereisten controleren

Zorg dat FFmpeg geïnstalleerd is:

```bash
ffmpeg -version
ffprobe -version
```

Installatie:
- **macOS:** `brew install ffmpeg`
- **Linux:** `sudo apt install ffmpeg`
- **Windows:** Download van ffmpeg.org

### 2️⃣ Audio voorbereiding

Zet alle m4a bestanden in één map, genaamd `mijn_audio`:

```
mijn_audio/
├── 01-intro.m4a
├── 02-eerste-nummer.m4a
├── 03-duet.m4a
└── 04-finale.m4a
```

**Belangrijk:** Naamformat moet `<nummer>-<titel>.m4a` zijn!

### 3️⃣ Afbeelding voorbereiding (optioneel)

Plaats je cover afbeelding in dezelfde map:

```
mijn_audio/
├── 01-intro.m4a
├── 02-eerste-nummer.m4a
├── cover.jpg          ← Afbeelding
└── ...
```

### 4️⃣ Video maken

**Optie A: Interactief menu (aanbevolen)**

```bash
python interactive_menu.py
```

Kies optie 1 of 3 en volg de stappen.

**Optie B: Command line**

Met afbeelding:
```bash
python audio_to_youtube_video.py ./mijn_audio cover.jpg output.mp4
```

Zonder afbeelding:
```bash
python audio_to_youtube_video.py ./mijn_audio output.mp4
```

**Optie C: Python script**

```python
from audio_to_youtube_video import AudioToYouTubeConverter

converter = AudioToYouTubeConverter(
    invoer_dir="./mijn_audio",
    afbeelding_pad="cover.jpg",
    output_bestand="mijn_nummer.mp4",
    resolutie="1080p"
)

converter.run()
```

### 5️⃣ Output gebruiken

Je krijgt:
- `mijn_nummer.mp4` - De video voor YouTube
- `mijn_nummer.txt` - Beschrijving met timestamps

**YouTube upload:**
1. Upload `mijn_nummer.mp4` naar YouTube
2. Kopieer tekst uit `mijn_nummer.txt` naar beschrijving veld
3. Klaar! 🎉

---

## 🧪 Testing met voorbeeld data

Wil je eerst testen? Genereer voorbeeld audiobestanden:

```bash
python setup_test.py
```

Dit maakt een `test_audio/` directory met voorbeeld bestanden.

Dan converteren:

```bash
python audio_to_youtube_video.py ./test_audio cover.jpg test_output.mp4
```

---

## 🎯 Veelgestelde vragen

**V: Hoe lang duurt het?**
A: Ongeveer 1 minuut per 10 minuten audio (hangt af van computer)

**V: Kan ik bestanden van YouTube importeren?**
A: Nee, maar je kunt YouTube audio downloaden met yt-dlp:
```bash
yt-dlp -x -f bestaudio "url" -o "%(title)s.m4a"
```

**V: Welke resolutie moet ik kiezen?**
A: 
- Langzaam internet → 720p
- Normaal → 1080p  
- Professioneel → 1440p

**V: Video wordt niet weergegeven?**
A: Probeer deze commando om te checken:
```bash
ffmpeg -i output.mp4 -vcodec copy -acodec copy -f null -
```

**V: Kan ik bestandsgrootte verkleinen?**
A: Ja, gebruik 720p resolutie of wijzig in script:
```python
# In audio_to_youtube_video.py, regel ~200
subprocess.run(..., "-crf", "28", ...)  # Lager = beter kwaliteit, grotere file
```

---

## 📝 Voorbeeld: DJ Mix Album

Mapstructuur:
```
album/
├── audio_to_youtube_video.py
├── interactive_menu.py
├── 01-opening.m4a
├── 02-track-1.m4a
├── 03-track-2.m4a
├── 04-track-3.m4a
└── artwork.jpg
```

Command:
```bash
python interactive_menu.py
# Kies: 1. Eenvoudige conversie
# Invoer: album/
# Afbeelding: album/artwork.jpg
# Output: album.mp4
# Resolutie: 1080p
```

Output:
- `album.mp4` ✓
- `album.txt` ✓

Vervolgens uploaden naar YouTube!

---

## 🚨 Problemen oplossen

**FFmpeg niet gevonden?**
```bash
# macOS
brew install ffmpeg

# Linux
sudo apt install ffmpeg

# Windows
# Download van https://ffmpeg.org/download.html
# Voeg toe aan PATH
```

**"Bestand volgt niet het formaat"?**
- Zorg dat bestanden eindigen op `.m4a`
- Format: `<nummer>-<titel>.m4a`
- Voorbeelden:
  - ✓ `01-intro.m4a`
  - ✓ `1-intro.m4a`
  - ✓ `001-intro.m4a`
  - ✗ `intro-01.m4a` (verkeerd)
  - ✗ `01_intro.m4a` (hyphens gebruiken)

**Video is zwart?**
- Afbeelding niet gevonden
- Check het pad
- Probeer zonder afbeelding te testen

**Verkeerde resolutie?**
- Controleer afbeelding aspect ratio
- Probeer andere afbeelding
- Zorg dat afbeelding niet corrupt is

---

## 💡 Tips

1. **Meerdere video's?** Gebruik batch conversie in `interactive_menu.py` optie 4

2. **Custom beschrijving?** Edit het `.txt` bestand handmatig voordat je uploadt

3. **Sneller conversie?** Gebruik 720p in plaats van 1080p

4. **Betere kwaliteit?** Zorg dat original m4a bestanden high quality zijn

5. **YouTube optimalisatie:**
   - Upload in 1080p+ voor YouTube processing
   - Thumbnail apart uploaden (cover.jpg)
   - Description timestamps helpen met SEO

---

## 📞 Support

- Check README.md voor uitgebreide documentatie
- Controleer FFmpeg installatie
- Zorg dat bestandsnamen juist zijn
- Test eerst met kleine bestanden

Veel succes! 🎵🎬
