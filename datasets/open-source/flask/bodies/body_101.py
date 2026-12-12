from l3.Runtime import _l_
try:
    import warnings
    _l_(18907)

except ImportError:
    pass

warnings.warn(
    "'templates_auto_reload' is deprecated and will be removed in Flask 2.3."
    " Use 'TEMPLATES_AUTO_RELOAD' in 'app.config' instead.",
    DeprecationWarning,
    stacklevel=2,
)
_l_(18908)
self.config["TEMPLATES_AUTO_RELOAD"] = value
_l_(18909)

