from l3.Runtime import _l_
"""Determine whether a FunctionDef is composite function.

    Args:
      func: A FunctionDef object.

    Returns:
      True iff `func` is composte function.
    """
aux = func.signature.name.startswith('composite_')
_l_(17140)
exit(aux)

