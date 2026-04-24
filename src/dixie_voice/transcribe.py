from functools import lru_cache
from pathlib import Path
from faster_whisper import WhisperModel


@lru_cache(maxsize=1)
def _load_model(name: str, device: str, compute_type: str) -> WhisperModel:
    return WhisperModel(name, device=device, compute_type=compute_type)


def transcribe(wav_path: Path, cfg: dict) -> str:
    model = _load_model(cfg["model"], cfg["device"], cfg["compute_type"])
    segments, _ = model.transcribe(str(wav_path), vad_filter=True)
    return " ".join(seg.text.strip() for seg in segments).strip()
