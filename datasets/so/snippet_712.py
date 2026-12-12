from l3.Runtime import _l_
try:
    import sys
    _l_(1767)

except ImportError:
    pass
try:
    import glob, os
    _l_(1769)

except ImportError:
    pass

os.chdir(sys.argv[1])
_l_(1770)
for file in glob.glob("*.py"):
    _l_(1773)

    source = open(file, 'r').read() + '\n'
    _l_(1771)
    compile(source, file, 'exec')
    _l_(1772)

