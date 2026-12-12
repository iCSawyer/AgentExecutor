# integer div, but deal with the 0's (GH#9144)
from l3.Runtime import _l_
df = pd.DataFrame({"first": [3, 4, 5, 8], "second": [0, 0, 0, 3]})
_l_(22244)
result = df / df
_l_(22245)

first = Series([1.0, 1.0, 1.0, 1.0])
_l_(22246)
second = Series([np.nan, np.nan, np.nan, 1])
_l_(22247)
expected = pd.DataFrame({"first": first, "second": second})
_l_(22248)
tm.assert_frame_equal(result, expected)
_l_(22249)

