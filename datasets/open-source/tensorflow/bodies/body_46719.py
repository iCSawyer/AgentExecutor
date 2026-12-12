from l3.Runtime import _l_
def test_fn(c):
    _l_(20388)

    global global_a
    _l_(20382)
    global global_b
    _l_(20383)
    if global_a:
        _l_(20386)

        global_b = c
        _l_(20384)
    else:
        global_b = c
        _l_(20385)
    aux = global_b
    _l_(20387)
    exit(aux)

node = self._parse_and_analyze(test_fn)
_l_(20389)
fn_body = node.body
_l_(20390)
self.assertHasLiveOut(fn_body[2], ('global_b',))
_l_(20391)
self.assertHasLiveIn(fn_body[2], ('global_a', 'c'))
_l_(20392)

