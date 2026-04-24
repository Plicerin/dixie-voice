from pathlib import Path
import click

from . import config as cfg_mod
from . import capture, transcribe, router, handlers


@click.group()
def cli() -> None:
    """Dixie Voice — voice interface to Dixie."""


@cli.command()
@click.option("--duration", default=None, type=int, help="Seconds to record (overrides config).")
def record(duration: int | None) -> None:
    """Capture audio, transcribe, route, dispatch."""
    cfg = cfg_mod.load()
    dur = duration or cfg["capture"]["default_duration_sec"]
    click.echo(f"[record] {dur}s — speak now…")
    wav = capture.record_fixed(
        duration_sec=dur,
        sample_rate=cfg["capture"]["sample_rate"],
        channels=cfg["capture"]["channels"],
    )
    click.echo(f"[transcribe] {wav}")
    text = transcribe.transcribe(wav, cfg["transcribe"])
    click.echo(f"[utterance] {text!r}")
    if not text:
        click.echo("[router] empty — skipping dispatch")
        return
    intent = router.route(text, wake_word=cfg["wake_word"])
    click.echo(f"[intent] {intent.name} — payload={intent.payload!r}")
    result = handlers.dispatch(intent.name, intent.payload, cfg)
    click.echo(result)


@cli.command(name="transcribe")
@click.argument("wav_path", type=click.Path(exists=True, path_type=Path))
def transcribe_cmd(wav_path: Path) -> None:
    """Transcribe a .wav without recording."""
    cfg = cfg_mod.load()
    click.echo(transcribe.transcribe(wav_path, cfg["transcribe"]))


@cli.command()
@click.argument("utterance")
def route_cmd(utterance: str) -> None:
    """Route a text utterance and dispatch — skip audio stack."""
    cfg = cfg_mod.load()
    intent = router.route(utterance, wake_word=cfg["wake_word"])
    click.echo(f"[intent] {intent.name} — payload={intent.payload!r}")
    result = handlers.dispatch(intent.name, intent.payload, cfg)
    click.echo(result)


# click uses the decorator name; alias `route` for CLI
cli.add_command(route_cmd, name="route")


if __name__ == "__main__":
    cli()
