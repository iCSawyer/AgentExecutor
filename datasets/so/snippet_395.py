from l3.Runtime import _l_
try:
    import sys
    _l_(2379)

except ImportError:
    pass
print("%s/%s" %(sys._getframe().f_code.co_filename, sys._getframe().f_code.co_name))
_l_(2380)

