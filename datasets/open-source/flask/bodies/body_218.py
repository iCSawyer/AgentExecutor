from l3.Runtime import _l_
aux = (
    isinstance(value, dict)
    and len(value) == 1
    and next(iter(value)) in self.serializer.tags
)
_l_(20896)
exit(aux)

