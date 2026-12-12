from l3.Runtime import _l_
df = frame_random_data_integer_multi_index
_l_(21169)
with pytest.raises(KeyError, match=r"^3$"):
    _l_(21171)

    df.loc[3]
    _l_(21170)

