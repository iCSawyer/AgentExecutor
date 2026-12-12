from l3.Runtime import _l_
larry = constant_op.constant([])
_l_(21904)
curly = constant_op.constant([])
_l_(21905)
with ops.control_dependencies([check_ops.assert_near(larry, curly)]):
    _l_(21907)

    out = array_ops.identity(larry)
    _l_(21906)
self.evaluate(out)
_l_(21908)

