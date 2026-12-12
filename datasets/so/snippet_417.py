from l3.Runtime import _l_
try:
    import csv
    _l_(1775)

except ImportError:
    pass
with open('some.csv', 'w', newline='') as f:
    _l_(1778)

    writer = csv.writer(f)
    _l_(1776)
    writer.writerow(l)  # this will output l as a single row.  
    _l_(1777)  # this will output l as a single row.  

