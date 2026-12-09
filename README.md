# filmora-mcp

> **Edit Wondershare Filmora projects by talking to an AI.**
> An unofficial, open-source [Model Context Protocol](https://modelcontextprotocol.io) server that lets Claude, ChatGPT and other MCP clients create and edit Filmora project files (`.wfp`).

"Cut the first 10 seconds, add a title that says *Day 1 in Iceland*, put some lo-fi music underneath and remove every pause longer than a second" — that's the goal. You describe the edit, the AI calls filmora-mcp's tools, and you open the result in Filmora to polish and export.

DaVinci Resolve already has an AI integration. Filmora — one of the most popular editors for creators — doesn't. This project fills that gap.

> ⚠️ **Early stage.** The `.wfp` format is undocumented, so v1.0 is being built on reverse-engineering research. Expect rough edges and always keep a backup of your projects.

---

## How it works

```mermaid
flowchart LR
    U[You] -->|natural language| C["MCP client<br/>(Claude Desktop, ChatGPT, …)"]
    C -->|MCP tool calls<br/>stdio| S[filmora-mcp server]
    S --> P["Project model<br/>(timeline, tracks, clips)"]
    P <-->|read / write| W[".wfp project file"]
    S -->|transcription| T["Speech-to-text<br/>(local Whisper)"]
    W -->|open, review, export| F[Wondershare Filmora 14.x]
```

```
┌──────────┐   prompt    ┌──────────────┐   MCP (stdio)   ┌────────────────┐
│   You    │ ──────────▶ │  MCP client  │ ──────────────▶ │  filmora-mcp   │
└──────────┘             │ Claude / GPT │ ◀────────────── │     server     │
                         └──────────────┘   tool results  └───────┬────────┘
                                                                  │ read / write
                                                          ┌───────▼────────┐
                                                          │  .wfp project  │
                                                          └───────┬────────┘
                                                                  │ open & export
                                                          ┌───────▼────────┐
                                                          │ Filmora 14.x   │
                                                          └────────────────┘
```

filmora-mcp works on **project files**, not on the running Filmora app: it reads a `.wfp`, applies edits to an in-memory timeline model, and writes a new `.wfp` you open in Filmora. No UI automation, no screen-clicking.

## Planned v1.0 tools

| Tool | What it does |
|---|---|
| `create_project` | Create a new, empty Filmora project with a given resolution and frame rate |
| `import_media` | Add video, audio or image files to the project's media library |
| `add_clip` | Place a media item on the timeline at a given track and time |
| `cut_range` | Split clips at the start and end of a time range |
| `delete_range` | Remove a time range from the timeline and close the gap (ripple delete) |
| `add_title` | Add a text/title overlay with position, duration and basic styling |
| `add_music` | Add a background music track, with volume and fade in/out |
| `describe_project` | Return a readable summary of the timeline: tracks, clips, titles, duration |
| `transcribe_and_cut` | Transcribe speech and cut silences, filler words or chosen phrases |

## Status

Target: **v1.0 in mid-December 2026.**

- [x] Repository, license and project skeleton
- [ ] `.wfp` format research (see [`docs/format/`](docs/format/README.md))
- [ ] Read a `.wfp` into a timeline model
- [ ] Write a `.wfp` that Filmora opens without errors
- [ ] MCP server scaffold (stdio transport)
- [ ] `create_project`, `import_media`, `add_clip`
- [ ] `cut_range`, `delete_range`
- [ ] `add_title`, `add_music`
- [ ] `describe_project`
- [ ] `transcribe_and_cut`
- [ ] Tests against real Filmora 14.x sample projects
- [ ] PyPI release and v1.0 tag

## Compatibility

| | Supported |
|---|---|
| Filmora | **14.x on Windows** (the only version tested for v1.0) |
| macOS Filmora | Not yet — contributions with sample projects welcome |
| Python | 3.10+ |
| MCP clients | Claude Desktop; any client that supports stdio MCP servers |

Older Filmora versions (12, 13) may use a different project format and are not supported.

## Installation

> Not yet published. Once v1.0 is out:

```bash
pip install filmora-mcp
```

Until then, from source:

```bash
git clone https://github.com/devrishal-organisation/filmora-mcp.git
cd filmora-mcp
pip install -e .
```

## Claude Desktop configuration

Add filmora-mcp to your Claude Desktop config file:

- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "filmora": {
      "command": "python",
      "args": ["-m", "filmora_mcp"],
      "env": {
        "FILMORA_PROJECTS_DIR": "C:\\Users\\<you>\\Documents\\Filmora Projects"
      }
    }
  }
}
```

Restart Claude Desktop, then try: *"Describe my project Iceland-Day-1.wfp."*

## Contributing

Contributions are very welcome — especially **format research**.

1. **Share sample projects.** The most useful thing you can do is contribute small `.wfp` files with a note of exactly what you did in Filmora to create them (e.g. "one clip, trimmed to 5s, one title at 2s"). Strip any personal media first.
2. **Document findings** in [`docs/format/`](docs/format/README.md).
3. **Open an issue** before starting a large change so we can agree on the approach.
4. **Pull requests:** fork, create a branch, keep changes focused, add tests where possible, and describe what you tested in Filmora.

Please be respectful: don't commit Filmora binaries, licensed assets, effects packs or anything you don't have the right to share.

## Disclaimer

**filmora-mcp is an independent, community project. It is not affiliated with, endorsed by, or sponsored by Wondershare Technology.** "Wondershare" and "Filmora" are trademarks of their respective owners and are used here only to describe compatibility.

This software edits project files in an undocumented format. Use it at your own risk and keep backups.

## License

[MIT](LICENSE) © 2026 Rishal Singh
