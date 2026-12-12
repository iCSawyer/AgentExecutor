# https://github.com/pandas-dev/pandas/issues/12649
from l3.Runtime import _l_
expected = Timestamp(2012, 1, 1)
_l_(20217)
result = to_datetime(input, format=format, exact=False)
_l_(20218)
assert result == expected
_l_(20219)

