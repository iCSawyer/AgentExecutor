from l3.Runtime import _l_
try:
    import os
    _l_(3357)

except ImportError:
    pass
def func(filename):
    _l_(3362)

    if os.path.exists(filename):
        _l_(3361)

        os.utime(filename)
        _l_(3358)
    else:
        with open(filename,'a') as f:
            _l_(3360)

            pass
            _l_(3359)

os.utime(filename,(atime,mtime))
_l_(3363)

