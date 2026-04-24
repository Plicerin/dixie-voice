from datetime import datetime
from pathlib import Path


def handle(payload: str, cfg: dict) -> str:
    handler_cfg = cfg["handlers"]["note"]
    now = datetime.now()
    target = Path(handler_cfg["path"].format(date=now.strftime("%Y-%m-%d")))
    target.parent.mkdir(parents=True, exist_ok=True)

    if not target.exists():
        target.write_text(
            f"---\ntype: voice-note\ntags: [voice, captured]\ncreated: {now.date()}\n---\n\n"
            f"# Voice notes — {now.date()}\n\n",
            encoding="utf-8",
        )

    stamp = now.strftime(handler_cfg["timestamp_format"])
    with target.open("a", encoding="utf-8") as f:
        f.write(f"- **{stamp}** — {payload}\n")

    return f"Noted → {target}"
