from l3.Runtime import _l_
"""Return a PathSpec matching gitignore content if present."""
gitignore = root / ".gitignore"
_l_(15663)
lines: List[str] = []
_l_(15664)
if gitignore.is_file():
    _l_(15667)

    with gitignore.open(encoding="utf-8") as gf:
        _l_(15666)

        lines = gf.readlines()
        _l_(15665)
try:
    _l_(15672)

    aux = PathSpec.from_lines("gitwildmatch", lines)
    _l_(15668)
    exit(aux)
except GitWildMatchPatternError as e:
    _l_(15671)

    err(f"Could not parse {gitignore}: {e}")
    _l_(15669)
    raise
    _l_(15670)

