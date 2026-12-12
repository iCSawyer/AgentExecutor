from l3.Runtime import _l_
"""See `maybe_increment_for_loop_variable` above for explanation."""
if (
    self._for_loop_depths
    and self._for_loop_depths[-1] == self.depth
    and leaf.type == token.NAME
    and leaf.value == "in"
):
    _l_(19749)

    self.depth -= 1
    _l_(19746)
    self._for_loop_depths.pop()
    _l_(19747)
    aux = True
    _l_(19748)
    exit(aux)
aux = False
_l_(19750)

exit(aux)

