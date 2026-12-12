# GH#37493
from l3.Runtime import _l_
val = 922337203685477580
_l_(21068)
df = DataFrame({"a": 1, "b": [val]})
_l_(21069)
result = getattr(df.groupby("a"), func)() - val
_l_(21070)
expected = DataFrame({"b": [0]}, index=Index([1], name="a"))
_l_(21071)
if func in ["cumsum", "cumprod"]:
    _l_(21073)

    expected = expected.reset_index(drop=True)
    _l_(21072)
tm.assert_frame_equal(result, expected)
_l_(21074)

