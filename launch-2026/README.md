# Launch reel, Vignette 1.0

Vertical, 1080 × 1920 at 30 fps, in Spanish (36.9 s) and US English (40.1 s). Daniel speaks to camera, in eight takes, one per line of `script.md`; the app's own recordings and screenshots, his photos and a folder graphic carry the rest.

Final files (on Daniel's Desktop, `~/Desktop/vignette/intro-video/muestras/`): `vignette-es-v7.mp4` and `vignette-en-v5.mp4` for Instagram and TikTok, and `…-4k.mp4` (2160 × 3840, the same picture scaled up) for YouTube Shorts, which gives 4K uploads a better codec and bitrate.

## Sources
- **Takes:** `~/Desktop/vignette/intro-video/vignette-{es,en}-{1..8}.mov` (2160 × 3840, 60 fps, from DaVinci Resolve).
- **Clean voice:** `~/Desktop/vignette/intro-video/audio/vignette-{es,en}-{1..8}.wav`, one per take and of the same length, cleaned with DeepFilterNet at full strength (Daniel compared three strengths on take es-1 and chose it). The renderer uses these WAVs when they exist, otherwise the takes' own sound.
- **App recordings:** `../../vignette-docs-media/output/launch-video/{es,en}/` (the Color Mixer on the hikers photo, and a recipe run), recorded by the app lead and approved by Daniel.
- **Screenshots for the burst:** the documentation's, `../../vignette-docs-media/output/*/{es,en}/*.png`, without the AI pages or the ones carrying numbered callouts.
- **Photos:** `~/Desktop/vignette/intro-video/muestras/fotos/`, Daniel's own.
- **Music:** see `music.md`.

## Timelines
`es.json` and `en.json` hold everything that differs between languages: each scene's take and its trim (`in`, `out`, in seconds of the take), the captions word for word as spoken (`[from, to, text]`, with an optional green strike `[word, at]`), the crops (`face`, `shot`), titles, the folder card, the camera moves over the app's recordings, the photo row (`cards`), the burst of screens (`burst`), the music's drop, the voice filter and the denoise.

## Making it
```sh
python3 reel.py es prep                 # extract each scene's frames at native resolution (denoised), and the person masks; into work-es/
python3 reel.py es still 2.0 13.5       # check single frames: work-es/still-*.jpg
python3 reel.py es render out.mp4 out-4k.mp4
```
To change a take's crop, delete its `work-<lang>/sN` folder and run `prep` again.

## The look, and why
- **Type:** Inter Tight for captions and titles, JetBrains Mono only in the folder card, as on the site. One accent: the site's green.
- **Captions:** 1–4 words at chest height, inside the platforms' safe zone (x 120–960, y 250–1600, left of x 845 below y 1135).
- **Grade:** `grade.neutro`. Daniel chose it over the warm grades: the wall reads white, not cream. Then a light sharpening, because the takes are soft at the source.
- **Denoise:** `hqdn3d=3:2.2:9:7` before the crop, Daniel's choice of three strengths. Less noise survives the networks' recompression better.
- **Crops:** close shots take a 1020 px wide window of the 4K take, medium 1270 px, wide the whole frame; each frame is cropped, pushed and scaled to 1080 in a single resample.
- **Cuts:** every cut has a reason, no fades. The photo row runs behind Daniel on "action photographer", the burst of screens on "with all the features", and the cards are flat.
- **Fixes worth keeping:** `rec_max` holds a recording before a change it shouldn't show (the English Color Mixer take outlasts the recording, whose panel jumps at 8.0 s). The burst's last screen holds with one slow push, and a burst should fill its line: the English one has 17 screens, the Spanish 12.
