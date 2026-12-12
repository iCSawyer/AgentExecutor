from l3.Runtime import _l_
dict = {i: i * 2 for i in xrange(10000000)}  
_l_(1990)  
# Slow and memory hungry.
for key, value in dict.items():
    _l_(1992)

    print(key,":",value)
    _l_(1991)

dict = {i: i * 2 for i in xrange(10000000)}  
_l_(1993)  
# More memory efficient.
for key, value in dict.iteritems():
    _l_(1995)

    print(key,":",value)
    _l_(1994)

