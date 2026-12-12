from l3.Runtime import _l_
try:
    from PIL import Image
    _l_(2039)

except ImportError:
    pass

im = Image.open('whatever.png')
_l_(2040)
width, height = im.size
_l_(2041)

