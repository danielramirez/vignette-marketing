# Working on this repo

Marketing content for Vignette, the RAW photo editor by DoubleTT: videos and posts for social networks. Each piece has its own folder (`launch-2026/` is the first) with its script, its timelines and the code that renders it.

This repo is separate from the site (`../vignette-site`) and from the app (`../vignette`) on purpose: the site session owns the website, the app lead owns the app, and this repo owns the pieces made to promote them.

- **Talk to Daniel in Spanish.** Files in this repo are written in US English. A piece is made in Spanish and in US English.
- **Commits:**
  - Never mention AI tools in commits, and add no co-author or attribution lines.
  - Commit locally only. There is no remote; Daniel decides if and where to push.
- **Never name commercial competitors**, in a piece, a script or a commit.
- **Never invent numbers or features.** Every claim comes from the published site (`../vignette-site/src/i18n/pages/`), `../vignette-site/notes/feature-facts.md`, or the app's code (`../vignette`). Those repos are read-only from here. Ask Daniel when unsure.
- **Don't publish, upload or post anything, and don't spend money** (music, stock, tools, generated shots) without Daniel's explicit OK.
- **Real material only:** Daniel on camera, recordings and screenshots of the app, and Daniel's own photos. No generated shots of people or of the app.
- **Music** must carry a licence that allows commercial use on Instagram, TikTok and YouTube. Record each track's source and licence in the piece's `music.md`. Daniel picks and downloads the track.
- **Captions** are what Daniel said, word for word, as recorded, even where the take differs from the script. Ask Daniel when the speech recognition is unsure.
- **Look:** the site's type and colours. Inter Tight for every caption and title; JetBrains Mono only inside file or folder graphics; the site's dark ground (#0a0b0d), ink (#eef0f2) and one accent, the site's green (#6befa0). Graphics are flat: no shadows.
- **Media stays out of git** (`.gitignore`): Daniel's takes and photos live on his Desktop, renders go to `~/Desktop/vignette/intro-video/muestras/`.
