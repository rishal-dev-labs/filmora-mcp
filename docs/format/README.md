# Filmora `.wfp` format research notes

Wondershare doesn't publish the `.wfp` project format. This folder collects what we learn about it so filmora-mcp can read and write projects reliably.

**Target version:** Filmora 14.x on Windows.

## How to contribute findings

For every finding, record:

- **Filmora version** (Help → About, e.g. 14.2.x) and OS
- **What you did** in Filmora, step by step
- **What changed** in the file (a diff between before/after saves is ideal)
- **Confidence:** confirmed / likely / guess

Keep sample projects tiny and free of personal media. Put them under `docs/format/samples/<short-name>/` with a `NOTES.md` describing how they were made.

## Open questions

- [ ] Container: is a `.wfp` a plain file, a ZIP/archive, or a proprietary binary? Is any part compressed or encrypted?
- [ ] Serialization of the project body (XML, JSON, other)?
- [ ] Project settings: resolution, frame rate, aspect ratio, duration
- [ ] Media library: how imported files are referenced (absolute paths, relative paths, IDs, hashes)
- [ ] Timeline: track model (video/audio/title tracks), ordering, locking
- [ ] Clips: start, in/out points, duration, speed; time units (frames, ms, ticks?)
- [ ] Titles/text: how text, font, position and duration are stored; template references
- [ ] Audio: volume, fade in/out, ducking
- [ ] Checksums or integrity fields that must be updated after an edit
- [ ] What Filmora does when it opens a file it considers invalid (error, silent repair, crash)
- [ ] Differences between 14.x minor versions

## Findings

_None yet — first findings will be added here._

| Area | Finding | Version | Confidence | Source/sample |
|---|---|---|---|---|
| | | | | |
