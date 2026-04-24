"""Standalone push-to-talk: hold space to record, release to stop.

Requires `keyboard` package (install separately). Needs admin on Windows
because global key hooks require elevated privileges there.
"""
from __future__ import annotations

from pathlib import Path
import tempfile
import time

import keyboard  # type: ignore
import numpy as np
import sounddevice as sd
from scipy.io import wavfile

from dixie_voice import config as cfg_mod
from dixie_voice import transcribe, router, handlers

SAMPLE_RATE = 16000
CHANNELS = 1
HOLD_KEY = "space"


def record_while_held(key: str) -> Path:
    chunks: list[np.ndarray] = []
    stream = sd.InputStream(samplerate=SAMPLE_RATE, channels=CHANNELS, dtype="int16")
    stream.start()
    print(f"[ptt] hold {key.upper()} to record, release to stop")
    keyboard.wait(key)
    while keyboard.is_pressed(key):
        data, _ = stream.read(1024)
        chunks.append(data.copy())
        time.sleep(0.01)
    stream.stop()
    stream.close()

    audio = np.concatenate(chunks, axis=0) if chunks else np.zeros(1, dtype="int16")
    tmp = Path(tempfile.mkstemp(suffix=".wav", prefix="dixie-ptt-")[1])
    wavfile.write(tmp, SAMPLE_RATE, audio)
    print(f"[ptt] captured {len(audio)/SAMPLE_RATE:.1f}s → {tmp}")
    return tmp


def main() -> None:
    cfg = cfg_mod.load()
    while True:
        wav = record_while_held(HOLD_KEY)
        text = transcribe.transcribe(wav, cfg["transcribe"])
        print(f"[utterance] {text!r}")
        if not text:
            continue
        intent = router.route(text, wake_word=cfg["wake_word"])
        print(f"[intent] {intent.name} — {intent.payload!r}")
        print(handlers.dispatch(intent.name, intent.payload, cfg))
        print("---")


if __name__ == "__main__":
    main()
