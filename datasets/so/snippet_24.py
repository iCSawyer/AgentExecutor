from l3.Runtime import _l_
try:
    import os
    _l_(36)

except ImportError:
    pass
try:
    import sys
    _l_(38)

except ImportError:
    pass
dir_path = os.path.dirname(__file__)
_l_(39)
sys.path.insert(0, dir_path)
_l_(40)
try:
    import cheese
    _l_(42)

except ImportError:
    pass
try:
    from vehicle_parts import *
    _l_(44)

except ImportError:
    pass
# etc.

