from l3.Runtime import _l_
try:
    import numpy as np
    _l_(532)

except ImportError:
    pass
try:
    import string
    _l_(534)

except ImportError:
    pass

if __name__ == '__main__':
    _l_(538)

    length = 16
    _l_(535)
    a = np.random.choice(list(string.ascii_uppercase + string.digits), length)                
    _l_(536)                
    print(''.join(a))
    _l_(537)

