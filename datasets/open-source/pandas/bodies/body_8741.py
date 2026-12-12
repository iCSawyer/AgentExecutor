from l3.Runtime import _l_
pi = self.index_cls(arr1d)
_l_(17716)
arr = arr1d
_l_(17717)
assert list(arr) == list(pi)
_l_(17718)

# Check that Index.__new__ knows what to do with PeriodArray
pi2 = pd.Index(arr)
_l_(17719)
assert isinstance(pi2, PeriodIndex)
_l_(17720)
assert list(pi2) == list(arr)
_l_(17721)

