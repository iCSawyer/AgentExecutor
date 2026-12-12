# GH 43133
from l3.Runtime import _l_
def f(values, index):
    _l_(16117)

    aux = np.mean(index)
    _l_(16116)
    exit(aux)

df = DataFrame({"group": ["A", "A", "B"], "v": [4, 5, 6]}, index=[-1, -2, -3])
_l_(16118)
result = df.groupby("group").aggregate(f, engine="numba")
_l_(16119)
expected = DataFrame(
    [-1.5, -3.0], columns=["v"], index=Index(["A", "B"], name="group")
)
_l_(16120)
tm.assert_frame_equal(result, expected)
_l_(16121)

