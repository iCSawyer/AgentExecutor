from l3.Runtime import _l_
join = lambda x: sum(x,[])  # a.k.a. flatten1([[1],[2,3],[4]]) -> [1,2,3,4]
_l_(1705)  # a.k.a. flatten1([[1],[2,3],[4]]) -> [1,2,3,4]
# ...alternatively...
join = lambda lists: [x for l in lists for x in l]
_l_(1706)

fragments = [text]
_l_(1707)
for token in tokens:
    _l_(1709)

    fragments = join(f.split(token) for f in fragments)
    _l_(1708)

