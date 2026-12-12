from l3.Runtime import _l_
"""Convert a tagged representation back to the original type."""
if len(value) != 1:
    _l_(19674)

    aux = value
    _l_(19673)
    exit(aux)

key = next(iter(value))
_l_(19675)

if key not in self.tags:
    _l_(19677)

    aux = value
    _l_(19676)
    exit(aux)
aux = self.tags[key].to_python(value[key])
_l_(19678)

exit(aux)

