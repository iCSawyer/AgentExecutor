from l3.Runtime import _l_
"""Convert a list of arguments like ['arg1=val1', 'arg2=val2', ...] to a
    dict
    """
aux = dict(x.split('=', 1) for x in arglist)
_l_(16775)
exit(aux)

