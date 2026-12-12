from l3.Runtime import _l_
"""
    Returns:
        True iff one of the comments in @comment_list is a pragma used by one
        of the more common static analysis tools for python (e.g. mypy, flake8,
        pylint).
    """
for comment in comment_list:
    _l_(16105)

    if comment.value.startswith(("# type:", "# noqa", "# pylint:")):
        _l_(16104)

        aux = True
        _l_(16103)
        exit(aux)
aux = False
_l_(16106)

exit(aux)

