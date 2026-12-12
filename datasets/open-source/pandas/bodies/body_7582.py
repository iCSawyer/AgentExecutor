from l3.Runtime import _l_
sorted_idx, _ = idx.sortlevel(0)
_l_(20735)

result = sorted_idx.slice_locs(("foo", "two"), ("qux", "one"))
_l_(20736)
assert result == (1, 5)
_l_(20737)

result = sorted_idx.slice_locs(None, ("qux", "one"))
_l_(20738)
assert result == (0, 5)
_l_(20739)

result = sorted_idx.slice_locs(("foo", "two"), None)
_l_(20740)
assert result == (1, len(sorted_idx))
_l_(20741)

result = sorted_idx.slice_locs("bar", "baz")
_l_(20742)
assert result == (2, 4)
_l_(20743)

