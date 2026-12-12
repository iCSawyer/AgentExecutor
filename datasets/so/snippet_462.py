from l3.Runtime import _l_
try:
    import inspect
    _l_(1431)

except ImportError:
    pass
method_names = [attr for attr in dir(self) if inspect.ismethod(getattr(self, attr))]
_l_(1432)
try:
    import inspect
    _l_(1434)

except ImportError:
    pass
methods = [member for member in [getattr(self, attr) for attr in dir(self)] if inspect.ismethod(member)]
_l_(1435)

