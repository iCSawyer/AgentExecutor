from l3.Runtime import _l_
try:
    import urllib.request
    _l_(2598)

except ImportError:
    pass
url = "http://www.google.com/"
_l_(2599)
request = urllib.request.Request(url)
_l_(2600)
response = urllib.request.urlopen(request)
_l_(2601)
print (response.read().decode('utf-8'))
_l_(2602)

