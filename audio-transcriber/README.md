# Audio Transcriber Skill

Transcribe audio recordings into structured Markdown with optional LLM-generated summaries (via Claude or GitHub Copilot CLI).

## Features

- **Markdown Output** — metadata table, timestamped transcript, meeting minutes, executive summary
- **Speaker Diarization** — identifies and labels different speakers
- **Intelligent Summaries** — LLM-generated meeting minutes with topics, decisions, and action items
- **Multi-language** — 99 languages with auto-detection
- **Zero Configuration** — auto-detects Faster-Whisper or Whisper
- **Privacy-First** — 100% local processing, no cloud uploads

## Installation

```bash
pip install faster-whisper tqdm rich   # recommended
# or
pip install openai-whisper tqdm rich   # fallback
```

Optional — for audio format conversion:
```bash
brew install ffmpeg   # macOS
apt install ffmpeg    # Linux
```

## Usage

```bash
agent> transcribe audio to markdown: meeting.mp3
agent> convert audio file to text: interview.wav
agent> generate meeting notes from recording: standup.mp3
```

Outputs:
- `transcript-YYYYMMDD-HHMMSS.md` — raw timestamped transcript
- `summary-YYYYMMDD-HHMMSS.md` — LLM-processed meeting minutes (if AI CLI available)

### Custom Prompt

Pass a custom prompt to control the summary format:

```bash
python3 scripts/transcribe.py meeting.mp3 --prompt "Extract only action items"
python3 scripts/transcribe.py meeting.mp3 --model small --output-dir ./notes
```

## Output Example

```markdown
# Audio Transcription

**File:** team-standup.mp3
**Language:** EN
**Date:** 2026-02-02 14:35:21

---

## Full Transcription

**[00:00:12 → 00:00:45]**
Good morning everyone. Let's start with updates from the frontend team.

**[00:00:46 → 00:01:23]**
We completed the dashboard redesign and deployed to staging yesterday.
```

The LLM summary adds meeting minutes with participants, topics, decisions, and action items.

## Troubleshooting

| Problem | Solution |
|---------|----------|
| No transcription tool found | `pip install faster-whisper` |
| Unsupported audio format | `brew install ffmpeg` / `apt install ffmpeg` |
| Slow processing | Use `--model tiny` or `--model base` |
| No summary generated | Install Claude CLI or GitHub Copilot CLI |

## License

MIT — see repository LICENSE file.

---

| Field | Value |
|-------|-------|
| Version | 2.1.0 |
| Author | Eric Andrade |
| Updated | 2026-03-19 |
| Platforms | GitHub Copilot CLI, Claude Code, Cursor IDE, and others |
| Tags | audio, transcription, whisper, meeting-minutes, speech-to-text |
