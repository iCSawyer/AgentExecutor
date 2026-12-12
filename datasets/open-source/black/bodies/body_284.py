from l3.Runtime import _l_
"""Return the child of `ancestor` that contains `descendant`."""
node: Optional[LN] = descendant
_l_(18888)
while node and node.parent != ancestor:
    _l_(18890)

    node = node.parent
    _l_(18889)
aux = node
_l_(18891)
exit(aux)

