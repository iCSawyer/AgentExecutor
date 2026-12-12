from l3.Runtime import _l_
@register.filter 
def pdb(element):
    _l_(1604)

    try:
        import pdb; 
        _l_(1602)

    except ImportError:
        pass
    aux = element
    _l_(1603)
    return aux

