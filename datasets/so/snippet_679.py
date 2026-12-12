# Sets the figure size temporarily but has to be set again the next plot
from l3.Runtime import _l_
plt.figure(figsize=(18,18))
_l_(2370)

sns.barplot(x=housing.ocean_proximity, y=housing.median_house_value)
_l_(2371)
plt.show()
_l_(2372)

