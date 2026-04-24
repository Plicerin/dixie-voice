# Dixie Voice

Hands-free voice interface to Dixie (Claude Code + wiki + local agents). Say "Dixie, take down this note: …" and it transcribes, routes, and dispatches.

## Status

Week 1 MVP — push-to-talk skeleton. Run `dixie-voice record` to capture, transcribe, and route a single utterance.

## Install

Requires Python 3.11+ and [PortAudio](https://www.portaudio.com/) (for `sounddevice`). On Windows, PortAudio ships with `sounddevice`.

```bash
cd dixie-voice
python -m venv .venv
. .venv/Scripts/activate      # Windows: .venv\Scripts\activate.bat
pip install -e .
cp config.example.yaml ~/.dixie-voice/config.yaml
```

First run downloads the Whisper `base.en` model (~150 MB) via `faster-whisper`.

## Usage

```bash
dixie-voice record                    # record 10s, transcribe, route, dispatch
dixie-voice record --duration 30      # longer window
dixie-voice transcribe path/to.wav    # transcribe an existing file
dixie-voice route "take down this note about the new logo"   # skip audio, test router
```

## Architecture

```
Hotkey / `dixie-voice record`
  → capture.py       (sounddevice, records to WAV)
  → transcribe.py    (faster-whisper, CPU or GPU)
  → router.py        (regex intent match, strips wake word)
  → handlers/*.py    (note append, Claude CLI passthrough, etc.)
```

See [Dixie Voice wiki page](../../wiki/wiki/apps/Dixie%20Voice.md) for the full spec.

## Roadmap

- [x] Week 1 — push-to-talk MVP (record → transcribe → route → file)
- [ ] Week 2 — wake word daemon (openWakeWord custom "Dixie" model)
- [ ] Week 3 — full command router + Claude CLI passthrough
- [ ] Week 4 — system tray UI, Piper TTS responses, settings window

## Layout

```
dixie-voice/
├── src/dixie_voice/
│   ├── __main__.py          # CLI entry
│   ├── config.py            # load ~/.dixie-voice/config.yaml
│   ├── capture.py           # audio capture → WAV
│   ├── transcribe.py        # Whisper wrapper
│   ├── router.py            # utterance → intent
│   └── handlers/
│       ├── note.py          # append to scratch file
│       └── passthrough.py   # forward to `claude -p`
├── tests/test_router.py
├── scripts/ptt.py           # standalone push-to-talk entrypoint
├── config.example.yaml
└── pyproject.toml
```

## License

TBD. Private project.
