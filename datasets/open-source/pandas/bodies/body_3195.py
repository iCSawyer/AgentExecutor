from l3.Runtime import _l_
s = Series([1.0, 1.5, np.nan, 2.5, 3.0])
_l_(20511)

df = DataFrame({"a": s, "b": s})
_l_(20512)

chg = df.pct_change()
_l_(20513)
expected = Series([np.nan, 0.5, 0.0, 2.5 / 1.5 - 1, 0.2])
_l_(20514)
edf = DataFrame({"a": expected, "b": expected})
_l_(20515)
tm.assert_frame_equal(chg, edf)
_l_(20516)

