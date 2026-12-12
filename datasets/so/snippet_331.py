from l3.Runtime import _l_
try:
    import zipfile
    _l_(78)

except ImportError:
    pass
with zipfile.ZipFile("file.zip","r") as zip_ref:
    _l_(80)

    zip_ref.extractall("targetdir")
    _l_(79)

