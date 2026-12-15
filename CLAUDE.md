# music-analysis-web

This repo is part of **Music Analysis**. Project context is in the `code-projects-sandbox`
hub repo, at `music-analysis-system/AGENTS.md`. Notes and decisions are in the
`music-analysis-ai-notes` repo. If those are next to this folder (`../AGENTS.md`), read them
first.

## This repo
The public NoteScope site, served by GitHub Pages from `main` (`.nojekyll`, no build step).
**This repo is public:** keep it to site content. No private notes, recordings you don't own,
or credentials.
- Pages: `index.html` (marketing) and `download.html` (download, Gatekeeper steps, samples),
  styled by `style.css`. No JavaScript, no external fonts or trackers.
- `assets/demo-riff.wav` is synthesized by `scripts/make_demo_audio.py` (an original riff, seed 5,
  which NoteScope transcribes exactly). Screenshots come from
  `NoteScope --snapshot` on that file; the tab/MusicXML/MIDI from `notescope-cli`.
- **Releasing a new app version:** run `Scripts/package-release.sh` in `music-analysis-app`,
  create a GitHub Release `v<version>` here with the zip, then update the version, size and
  SHA-256 in `download.html` and the version on `index.html`.
- Check: `python3 scripts/check_site.py` (links, anchors, alt text, version matches the app).

## Rules
- **Work on a branch.** Agents never push to `main` directly.
- **On the Mac, finish through ReviewIt:** `create_build`, then `propose_commit`.
- **In cloud sessions, push a branch** and note that it needs a ReviewIt build.
