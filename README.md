# AI Interview Reel Skill

[![tests](https://github.com/Ranjitrj1707/ai-interview-reel-skill/actions/workflows/tests.yml/badge.svg)](https://github.com/Ranjitrj1707/ai-interview-reel-skill/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A [Claude skill](https://claude.com/skills) that turns a two-person script into a finished vertical video using AI video models.

AI dialogue clips often move the wrong person's mouth. This skill packages a workflow for preventing that in the prompt, catching it before the edit, and fixing it without paying for another clip.

## What it does

| Step | What you get |
| --- | --- |
| Split | A script cut into 8-second clips that are not rushed |
| Prompt | A template that keeps each line with the right speaker |
| Check | A frame grid for comparing mouths with the words |
| Edit | Caption, pacing and sound rules for short-form video |
| Export | A 1080x1920, 30 fps mp4 at about -14 LUFS |

## Install

You need Python 3.8+ and [FFmpeg](https://ffmpeg.org/).

```bash
git clone https://github.com/Ranjitrj1707/ai-interview-reel-skill.git ~/.claude/skills/ai-interview-reel
```

Then ask Claude Code: *"Make an interview Reel from this script."* Try it with [the example script](examples/script.md).

## Use the tools on their own

```bash
# Frame grid for checking lip-sync
python3 scripts/contact_sheet.py clip.mp4 --fps 3

# Final vertical export with normalized audio
python3 scripts/export_reel.py edit.mp4 final.mp4
```

## Limits

- It does not generate video itself; you need access to an AI video model.
- Lip-sync is checked by eye, with the frame grid as an aid.
- No video, fonts or sound effects are included.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Prompt notes for other video models are especially useful.

## License

[MIT](LICENSE)
