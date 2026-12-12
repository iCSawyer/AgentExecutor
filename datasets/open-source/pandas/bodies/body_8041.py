from l3.Runtime import _l_
index = Index(vals, name=dtype)
_l_(17735)
result = index._simple_new(index.values, dtype)
_l_(17736)
tm.assert_index_equal(result, index)
_l_(17737)

