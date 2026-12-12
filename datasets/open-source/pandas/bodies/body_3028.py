from l3.Runtime import _l_
with pytest.raises(ValueError, match="No axis named 2 for object type DataFrame"):
    _l_(16387)

    float_frame.add_prefix("foo#", axis=2)
    _l_(16386)

with pytest.raises(ValueError, match="No axis named 2 for object type DataFrame"):
    _l_(16389)

    float_frame.add_suffix("foo#", axis=2)
    _l_(16388)

