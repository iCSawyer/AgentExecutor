from l3.Runtime import _l_
methods = [(func, getattr(o, func)) for func in dir(o) if callable(getattr(o, func))]
_l_(2532)

methods = inspect.getmembers(o, predicate=inspect.ismethod)
_l_(2533)

