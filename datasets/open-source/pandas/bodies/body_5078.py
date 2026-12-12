# GH 26039
from l3.Runtime import _l_
opname = compare_operators_no_eq_ne
_l_(15924)

assert getattr(NaT, opname)(other) is False
_l_(15925)

op = getattr(operator, opname.strip("_"))
_l_(15926)
assert op(NaT, other) is False
_l_(15927)
assert op(other, NaT) is False
_l_(15928)

