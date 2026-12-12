from l3.Runtime import _l_
if value < attr_def.minimum:
    _l_(21173)

    raise ValueError(f"Attr '{arg_name}' of '{op_type_name}' Op passed {value} "
                     f"less than minimum {attr_def.minimum}.")
    _l_(21172)

