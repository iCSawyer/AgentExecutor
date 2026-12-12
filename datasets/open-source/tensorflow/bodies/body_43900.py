from l3.Runtime import _l_
s = 0
_l_(21811)
for pr in iterable:
    _l_(21813)

    # TODO(mdan): It would be nice to be able to write s = s * 10 + pr.
    s = s * 10 + strat.reduce('SUM', pr, axis=0)
    _l_(21812)
aux = s
_l_(21814)
exit(aux)

