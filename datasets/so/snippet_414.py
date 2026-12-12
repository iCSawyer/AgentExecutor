from l3.Runtime import _l_
def combinations(arr, carry):
    _l_(482)

    for i in range(len(arr)):
        _l_(481)

        yield carry + arr[i]
        _l_(479)
        yield from combinations(arr[i + 1:], carry + arr[i])
        _l_(480)

