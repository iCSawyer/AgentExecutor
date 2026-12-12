from l3.Runtime import _l_
"""
    Main recursive function
    Designed for the most basic use case of pd.json_normalize(data)
    intended as a performance improvement, see #15621

    Parameters
    ----------
    data : Any
        Type dependent on types contained within nested Json
    key_string : str
        New key (with separator(s) in) for data
    normalized_dict : dict
        The new normalized/flattened Json dict
    separator : str, default '.'
        Nested records will generate names separated by sep,
        e.g., for sep='.', { 'foo' : { 'bar' : 0 } } -> foo.bar
    """
if isinstance(data, dict):
    _l_(22374)

    for key, value in data.items():
        _l_(22372)

        new_key = f"{key_string}{separator}{key}"
        _l_(22364)

        if not key_string:
            _l_(22370)

            if sys.version_info < (3, 9):
                _l_(22369)

                try:
                    from pandas.util._str_methods import removeprefix
                    _l_(22366)

                except ImportError:
                    pass

                new_key = removeprefix(new_key, separator)
                _l_(22367)
            else:
                new_key = new_key.removeprefix(separator)
                _l_(22368)

        _normalise_json(
            data=value,
            key_string=new_key,
            normalized_dict=normalized_dict,
            separator=separator,
        )
        _l_(22371)
else:
    normalized_dict[key_string] = data
    _l_(22373)
aux = normalized_dict
_l_(22375)
exit(aux)

