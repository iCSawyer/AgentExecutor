from l3.Runtime import _l_
somedict = {}
_l_(518)
print(somedict[3]) # KeyError
_l_(519) # KeyError

someddict = defaultdict(int)
_l_(520)
print(someddict[3]) # print int(), thus 0
_l_(521) # print int(), thus 0

