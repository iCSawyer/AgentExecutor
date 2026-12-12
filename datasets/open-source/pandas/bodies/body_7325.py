# GH#30655 behavior matches DatetimeIndex

from l3.Runtime import _l_
tdi = TimedeltaIndex(["1 Day", "2 Days", None, "3 Days", "4 Days"])
_l_(16761)
result = tdi.delete(2)
_l_(16762)
assert result.freq is None
_l_(16763)

