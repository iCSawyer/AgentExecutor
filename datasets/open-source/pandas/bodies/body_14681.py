# https://github.com/pandas-dev/pandas/issues/20968
# sharex can now be switched check whether the right
# pair of axes is turned on or off

from l3.Runtime import _l_
df = DataFrame(
    {
        "a": [-1.43, -0.15, -3.70, -1.43, -0.14],
        "b": [0.56, 0.84, 0.29, 0.56, 0.85],
        "c": [0, 1, 2, 3, 1],
    },
    index=[0, 1, 2, 3, 4],
)
_l_(21936)
axes = df.groupby("c").boxplot(**kwargs)
_l_(21937)
self._assert_xtickslabels_visibility(axes, expected)
_l_(21938)

