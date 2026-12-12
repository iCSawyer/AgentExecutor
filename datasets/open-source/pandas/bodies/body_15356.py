from l3.Runtime import _l_
slice1 = string_series[[1, 2, 3]]
_l_(15894)
slice2 = object_series[[1, 2, 3]]
_l_(15895)
assert string_series.index[2] == slice1.index[1]
_l_(15896)
assert object_series.index[2] == slice2.index[1]
_l_(15897)
assert string_series[2] == slice1[1]
_l_(15898)
assert object_series[2] == slice2[1]
_l_(15899)

