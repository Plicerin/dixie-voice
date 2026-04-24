from pathlib import Path
import os
import yaml

DEFAULT_CONFIG_PATH = Path.home() / ".dixie-voice" / "config.yaml"


def load(path: Path | None = None) -> dict:
    path = path or Path(os.environ.get("DIXIE_VOICE_CONFIG", DEFAULT_CONFIG_PATH))
    if not path.exists():
        raise FileNotFoundError(
            f"No config at {path}. Copy config.example.yaml there and edit."
        )
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)
