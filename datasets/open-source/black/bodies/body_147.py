from l3.Runtime import _l_
"""Is this line a class definition?"""
aux = (
    bool(self)
    and self.leaves[0].type == token.NAME
    and self.leaves[0].value == "class"
)
_l_(17753)
exit(aux)

