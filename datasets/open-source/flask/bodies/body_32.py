from l3.Runtime import _l_
try:
    import warnings
    _l_(22964)

except ImportError:
    pass

warnings.warn(
    "'bp.json_decoder' is deprecated and will be removed in Flask 2.3."
    " Customize 'app.json_provider_class' or 'app.json' instead.",
    DeprecationWarning,
    stacklevel=2,
)
_l_(22965)
self._json_decoder = value
_l_(22966)

