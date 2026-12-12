# GH#40722
from l3.Runtime import _l_
expected = np.array([False, False])
_l_(17783)
result = NaT == other
_l_(17784)
tm.assert_numpy_array_equal(result, expected)
_l_(17785)
result = other == NaT
_l_(17786)
tm.assert_numpy_array_equal(result, expected)
_l_(17787)

expected = np.array([True, True])
_l_(17788)
result = NaT != other
_l_(17789)
tm.assert_numpy_array_equal(result, expected)
_l_(17790)
result = other != NaT
_l_(17791)
tm.assert_numpy_array_equal(result, expected)
_l_(17792)

for symbol, op in [
    ("<=", operator.le),
    ("<", operator.lt),
    (">=", operator.ge),
    (">", operator.gt),
]:
    _l_(17800)

    msg = f"'{symbol}' not supported between"
    _l_(17793)

    with pytest.raises(TypeError, match=msg):
        _l_(17795)

        op(NaT, other)
        _l_(17794)

    if other.dtype == np.dtype("object"):
        _l_(17797)

        # uses the reverse operator, so symbol changes
        msg = None
        _l_(17796)
    with pytest.raises(TypeError, match=msg):
        _l_(17799)

        op(other, NaT)
        _l_(17798)

