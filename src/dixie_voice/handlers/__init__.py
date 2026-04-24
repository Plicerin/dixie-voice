from .note import handle as note_handle
from .ingest import handle as ingest_handle
from .passthrough import handle as passthrough_handle

HANDLERS = {
    "note":        note_handle,
    "ingest":      ingest_handle,
    "passthrough": passthrough_handle,
    # stubs — wire up as handlers are written
    "query":       passthrough_handle,
    "reminder":    passthrough_handle,
    "open":        passthrough_handle,
    "status":      passthrough_handle,
    "idea":        passthrough_handle,
}


def dispatch(intent_name: str, payload: str, cfg: dict) -> str:
    handler = HANDLERS.get(intent_name, passthrough_handle)
    return handler(payload, cfg)
