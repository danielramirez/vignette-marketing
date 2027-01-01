# Vignette marketing

Videos and posts that promote Vignette. Each piece has its own folder.

| Folder | Piece |
| --- | --- |
| `launch-2026/` | The Vignette 1.0 launch reel: vertical, about 37 s (Spanish) and 40 s (English), Daniel to camera, for Instagram, TikTok and YouTube Shorts |

What comes next: `series-2027.md`, the two series (shorts and tutorials) and their rough calendar.

Shared by every piece:
- `fonts/`: Inter Tight and JetBrains Mono as TTF (converted from the site's `@fontsource-variable` packages; SIL Open Font License, texts beside them).
- `brand/app-icon.png`: the app icon, 360 px, from the site's `src/assets/brand/app-icon.svg`.
- `tools/person-mask.swift`: a person mask for every frame of a folder (macOS Vision), so titles can sit behind the speaker.
- `tools/face-center.swift`: where the face sits in a take, for its crop.

## Requirements
- macOS with Swift (Xcode command-line tools), ffmpeg, and Python 3 with numpy and Pillow.
- For speech: whisper.cpp (`brew install whisper-cpp`) and its `ggml-small.bin` model in `~/.cache/whisper.cpp/`.
- For clean voice: DeepFilterNet in its own environment:
  ```sh
  uv venv -p 3.11 ~/.venvs/dfn
  uv pip install -p ~/.venvs/dfn/bin/python "torch==2.0.1" "torchaudio==2.0.2" "numpy<2" deepfilternet
  ```
