from l3.Runtime import _l_
c = constant_op.constant(3.0)
_l_(21102)
self.assertEqual([b"loc:@a", b"loc:@b"], c.op.colocation_groups())
_l_(21103)
aux = c
_l_(21104)
exit(aux)

