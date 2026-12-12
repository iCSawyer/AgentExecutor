from l3.Runtime import _l_
try:
    import warnings
    _l_(22590)

except ImportError:
    pass

warnings.warn(
    "'JSONDecoder' is deprecated and will be removed in"
    " Flask 2.3. Use 'Flask.json' to provide an alternate"
    " JSON implementation instead.",
    DeprecationWarning,
    stacklevel=3,
)
_l_(22591)
super().__init__(**kwargs)
_l_(22592)

