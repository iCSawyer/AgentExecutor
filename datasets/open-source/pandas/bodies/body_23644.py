from l3.Runtime import _l_
"""
    Takes a bytes instance and pads it with null bytes until it's length chars.
    """
if isinstance(name, str):
    _l_(20336)

    name = bytes(name, "utf-8")
    _l_(20335)
aux = name + b"\x00" * (length - len(name))
_l_(20337)
exit(aux)

