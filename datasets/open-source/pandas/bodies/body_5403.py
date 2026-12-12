# GH 25017
from l3.Runtime import _l_
d = datetime(2019, 10, 27, 2, 30)
_l_(17568)
ts = Timestamp(d, tz=tz).as_unit(unit)
_l_(17569)
result = ts.replace(hour=1, fold=fold)
_l_(17570)
expected = Timestamp(datetime(2019, 10, 27, 1, 30)).tz_localize(
    tz, ambiguous=not fold
)
_l_(17571)
assert result == expected
_l_(17572)
assert result._creso == getattr(NpyDatetimeUnit, f"NPY_FR_{unit}").value
_l_(17573)

