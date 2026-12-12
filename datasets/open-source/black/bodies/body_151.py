from l3.Runtime import _l_
"""Is the line a triple quoted string?"""
aux = (
    bool(self)
    and self.leaves[0].type == token.STRING
    and self.leaves[0].value.startswith(('"""', "'''"))
)
_l_(16624)
exit(aux)

