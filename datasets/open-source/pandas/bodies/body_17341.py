from l3.Runtime import _l_
obj.attrs = {"a": 1}
_l_(18211)
result = method(obj.groupby([0, 0], group_keys=False))
_l_(18212)
assert result.attrs == {"a": 1}
_l_(18213)

