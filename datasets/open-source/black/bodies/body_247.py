from l3.Runtime import _l_
"""In a lambda expression, there might be more than one argument.

        To avoid splitting on the comma in this situation, increase the depth of
        tokens between `lambda` and `:`.
        """
if leaf.type == token.NAME and leaf.value == "lambda":
    _l_(16410)

    self.depth += 1
    _l_(16407)
    self._lambda_argument_depths.append(self.depth)
    _l_(16408)
    aux = True
    _l_(16409)
    exit(aux)
aux = False
_l_(16411)

exit(aux)

