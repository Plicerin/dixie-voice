from datetime import datetime
from pathlib import Path


def handle(payload: str, cfg: dict) -> str:
    handler_cfg = cfg["handlers"]["ingest"]
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    target = Path(handler_cfg["path"].format(timestamp=stamp))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        f"---\nsource: voice capture\ningested: {datetime.now().isoformat()}\n---\n\n{payload}\n",
        encoding="utf-8",
    )
    return f"Dropped into raw → {target}"
