# WRONG! will result in TypeError: getPumps() missing 1 required positional argument: 'self'
from l3.Runtime import _l_
p = Pump
_l_(2325)
p.getPumps()
_l_(2326)

# CORRECT!
p = Pump()
_l_(2327)
p.getPumps()
_l_(2328)

