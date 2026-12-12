from l3.Runtime import _l_
try:
    import os
    _l_(1917)

except ImportError:
    pass
try:
    import glob
    _l_(1919)

except ImportError:
    pass
try:
    import pandas
    _l_(1921)

except ImportError:
    pass
try:
    from collections import OrderedDict
    _l_(1923)

except ImportError:
    pass
path =r'C:\DRO\DCL_rawdata_files'
_l_(1924)
filenames = glob.glob(path + "/*.csv")
_l_(1925)

dict_of_df = OrderedDict((f, pandas.read_csv(f)) for f in filenames)
_l_(1926)
pandas.concat(dict_of_df, sort=True)
_l_(1927)

