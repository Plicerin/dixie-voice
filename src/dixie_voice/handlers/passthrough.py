import subprocess


def handle(payload: str, cfg: dict) -> str:
    if not payload:
        return "(empty utterance, nothing dispatched)"
    passthrough_cfg = cfg["handlers"]["passthrough"]
    cmd = [passthrough_cfg["claude_cmd"], *passthrough_cfg.get("extra_args", []), payload]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout.strip() or result.stderr.strip()
