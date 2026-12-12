from l3.Runtime import _l_
dtype = SparseDtype("int", 1)
_l_(19149)
result = SparseDtype(dtype, fill_value=2)
_l_(19150)
expected = SparseDtype("int", 2)
_l_(19151)
assert result == expected
_l_(19152)

