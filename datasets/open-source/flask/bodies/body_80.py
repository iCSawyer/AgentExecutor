from l3.Runtime import _l_
try:
    import warnings
    _l_(22576)

except ImportError:
    pass

warnings.warn(
    "'session_cookie_name' is deprecated and will be removed in Flask 2.3. Use"
    " 'SESSION_COOKIE_NAME' in 'app.config' instead.",
    DeprecationWarning,
    stacklevel=2,
)
_l_(22577)
self.config["SESSION_COOKIE_NAME"] = value
_l_(22578)

