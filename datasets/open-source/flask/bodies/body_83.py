from l3.Runtime import _l_
"""Enable this to use the ``X-Sendfile`` feature, assuming the server supports
        it, from :func:`~flask.send_file`.

        .. deprecated:: 2.2
            Will be removed in Flask 2.3. Use ``app.config["USE_X_SENDFILE"]`` instead.
        """
try:
    import warnings
    _l_(15674)

except ImportError:
    pass

warnings.warn(
    "'use_x_sendfile' is deprecated and will be removed in Flask 2.3. Use"
    " 'USE_X_SENDFILE' in 'app.config' instead.",
    DeprecationWarning,
    stacklevel=2,
)
_l_(15675)
aux = self.config["USE_X_SENDFILE"]
_l_(15676)
exit(aux)

