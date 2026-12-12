from l3.Runtime import _l_
try:
    import requests
    _l_(2845)

except ImportError:
    pass
try:
    from ipywidgets import Image
    _l_(2847)

except ImportError:
    pass

Image(value=requests.get('https://octodex.github.com/images/yaktocat.png').content)
_l_(2848)

