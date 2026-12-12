from l3.Runtime import _l_
try:
    import pandas as pd
    _l_(1953)

except ImportError:
    pass
raw_data['Mycol'] =  pd.to_datetime(raw_data['Mycol'], infer_datetime_format=True)
_l_(1954)

