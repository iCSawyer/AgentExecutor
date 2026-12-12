from l3.Runtime import _l_
"""Get whether the user has disabled loading default dotenv files by
    setting :envvar:`FLASK_SKIP_DOTENV`. The default is ``True``, load
    the files.

    :param default: What to return if the env var isn't set.
    """
val = os.environ.get("FLASK_SKIP_DOTENV")
_l_(20154)

if not val:
    _l_(20156)

    aux = default
    _l_(20155)
    exit(aux)
aux = val.lower() in ("0", "false", "no")
_l_(20157)

exit(aux)

