# Assuming your df has 4 columns (str, int, str, bool)
from l3.Runtime import _l_
df.loc[df.shape[0]] = ['col1Value', 100, 'col3Value', False] 
_l_(2493) 

df.loc[len(df)] = ['col1Value', 100, 'col3Value', False] 
_l_(2494) 

