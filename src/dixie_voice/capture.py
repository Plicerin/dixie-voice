from pathlib import Path
import tempfile
import numpy as np
import sounddevice as sd
from scipy.io import wavfile


def record_fixed(duration_sec: int, sample_rate: int = 16000, channels: int = 1) -> Path:
    frames = int(duration_sec * sample_rate)
    audio = sd.rec(frames, samplerate=sample_rate, channels=channels, dtype="int16")
    sd.wait()
    return _write_wav(audio, sample_rate)


def _write_wav(audio: np.ndarray, sample_rate: int) -> Path:
    tmp = Path(tempfile.mkstemp(suffix=".wav", prefix="dixie-")[1])
    wavfile.write(tmp, sample_rate, audio)
    return tmp
