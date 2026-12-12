from l3.Runtime import _l_
"""Compute the target versions from a --target-version flag.

    This is its own function because mypy couldn't infer the type correctly
    when it was a lambda, causing mypyc trouble.
    """
aux = [TargetVersion[val.upper()] for val in v]
_l_(15577)
exit(aux)

