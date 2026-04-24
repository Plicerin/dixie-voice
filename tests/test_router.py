from dixie_voice.router import route, strip_wake_word


def test_strip_wake_word_variants():
    assert strip_wake_word("Dixie, take down a note") == "take down a note"
    assert strip_wake_word("Hey Dixie, do the thing") == "do the thing"
    assert strip_wake_word("dixie open Reminisce") == "open Reminisce"
    assert strip_wake_word("no wake word here") == "no wake word here"


def test_route_note():
    i = route("Dixie, take down this note: the logo needs more orange")
    assert i.name == "note"
    assert i.payload == "the logo needs more orange"


def test_route_note_with_about():
    i = route("Dixie, take down a note about the new logo: make it orange")
    assert i.name == "note"
    assert i.payload == "make it orange"


def test_route_ingest():
    i = route("Dixie, ingest this: https://example.com/paper.pdf")
    assert i.name == "ingest"
    assert "example.com" in i.payload


def test_route_query():
    i = route("Dixie, what do we know about Reminisce")
    assert i.name == "query"
    assert i.payload == "Reminisce"


def test_route_reminder():
    i = route("Dixie, remind me to ship Pixel Soccer League")
    assert i.name == "reminder"
    assert i.payload == "ship Pixel Soccer League"


def test_route_open():
    i = route("Dixie, open Alien Crush")
    assert i.name == "open"
    assert i.payload == "Alien Crush"


def test_route_status():
    i = route("Dixie, status")
    assert i.name == "status"
    assert i.payload == ""


def test_route_idea_for_games():
    i = route("Dixie, new idea for games: underwater platformer")
    assert i.name == "idea"
    assert i.payload == "underwater platformer"


def test_route_passthrough_fallback():
    i = route("Dixie, how tall is the Eiffel Tower")
    assert i.name == "passthrough"
    assert "Eiffel" in i.payload
