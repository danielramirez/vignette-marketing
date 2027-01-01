# Video series, 2027

The launch reel is published on TikTok, YouTube and Instagram. Two series follow it. Names chosen by Daniel on 2027-01-01.

| | Spanish | English | Where |
| --- | --- | --- | --- |
| Shorts | **Anatomía de una foto** | **Inside the Photo** | Reels, TikTok, YouTube Shorts |
| Tutorials | **Sin esconder nada** | **Nothing Hidden** | YouTube; perhaps Instagram as a post |

The series share material: a short shows a feature at work on a photo, and a tutorial explains it.

## Anatomía de una foto / Inside the Photo
One photo, from RAW to final, with the adjustments and tools step by step. No voice. Proposed format, to be settled with the pilot:
- Vertical, 20 to 35 s, 4 to 6 adjustments: only the ones that change the photo.
- Opens on the photo split between RAW and final, goes back to the RAW, then the steps. Closes on a full sweep from RAW to final, and vignette.photos.
- Tight framing on the photo and the control that moves. On-screen text names the tool and what it solves.
- Recorded in full-screen editing (Shift+F) where possible: the photo fills the screen and the panel floats over it. It isn't available in the Nodes view.
- One edit, recorded with the app in Spanish and in English.

### The before/after line
The signature of the series, taken from the site's home page (`../vignette-site/src/components/HeroLiveEdit.astro`): a thin white vertical line sweeps left to right, from the RAW to the edited photo, with the same soft easing (`cubic-bezier(0.6, 0, 0.3, 1)`).
- **Opening, about 1 s:** the first frame is already split, half RAW and half final, and doubles as the cover. The line finishes its sweep, then the video goes back to the RAW.
- **Between steps, about 1 s, only when needed:** for a change that lands at once (black and white, a mask's result). A moving slider already shows its own change. Not on every step, so the closing keeps its force.
- **Closing, about 2 s:** the full sweep, the video's main moment. The video's 4 to 6 adjustments, with their real values, can light up beside the photo as on the site.
- **Different from the site:** faster (the site's sweep takes about 4 s), a slightly thicker line so it reads on a phone, and no shadow, since graphics are flat.
- **Same framing on both sides:** export the RAW and the final with the same crop, rotation and lens correction, or the picture jumps at the line. When the crop is one of the steps, show it on its own, before the others.
- **The before is the real RAW,** never made worse to exaggerate the change.

The timings are a starting point: test the opening and the closing with the pilot's photo, for Daniel's approval, before recording the rest.

## Sin esconder nada / Nothing Hidden
Daniel at the desk, one tool per video. Proposed format, to be settled with the pilot:
- Horizontal, 4 to 7 minutes. The title is the problem the tool solves, with the series name at the end.
- Daniel on camera to open, to close and to explain a judgement; the app's screen for the rest.
- For Instagram, a vertical cut of 60 to 90 s with the main idea, so frame the camera with room to crop.
- The first one is made in both languages; then decide whether the second recording is worth it.

## Rough calendar
Dates are weeks, and depend on how long the pilots take. Genres vary on purpose (action, nature, landscape, portrait): Vignette is for every kind of photography.

| Week of | Short | Tutorial |
| --- | --- | --- |
| Jan 4 | Choose photos, write scripts | Write the pilot |
| Jan 11 | Record and edit the pilot | Record and edit the pilot |
| Jan 18 | Portrait: Adjust on photo | |
| Jan 25 | Landscape: masks for the sky | Adjust on photo: see what will change before you touch it |
| Feb 1 | Action: full-screen editing | |
| Feb 8 | Nature: Ask AI | |
| Feb 15 | Black and white portrait: the command palette only | Command palette and Ask AI: editing by typing |
| Feb 22 | Landscape: editing with nodes | |
| Mar 1 | Action: from the burst to the final photo | |
| Mar 8 | Nature: one recipe for a whole series | Nodes: the same edit, seen from inside |
| Mar 29 | | Recipes: from one photo to a hundred |

For the next season: tutorials on combining masks and on finding the sharpest photo of a burst.

## Facts to respect
Checked in `../vignette-site/notes/feature-facts.md` and the app's code; check each claim again when writing its script.
- Full-screen editing is in 1.0.0.
- Ask AI proposes steps you can change or remove, and nothing applies until you confirm. Its model is a separate download, offered only on computers with 16 GB of RAM or more: say so in the video.

## Open
- The RAW files: Daniel chooses them, and confirms that recognizable people agree to appear in a promotional video.
- Music for the shorts: Daniel picks it, under the licence rule in `CLAUDE.md`.
