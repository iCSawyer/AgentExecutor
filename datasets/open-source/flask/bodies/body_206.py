from l3.Runtime import _l_
"""Serialize data as JSON.

    If :data:`~flask.current_app` is available, it will use its
    :meth:`app.json.dumps() <flask.json.provider.JSONProvider.dumps>`
    method, otherwise it will use :func:`json.dumps`.

    :param obj: The data to serialize.
    :param kwargs: Arguments passed to the ``dumps`` implementation.

    .. versionchanged:: 2.2
        Calls ``current_app.json.dumps``, allowing an app to override
        the behavior.

    .. versionchanged:: 2.2
        The ``app`` parameter will be removed in Flask 2.3.

    .. versionchanged:: 2.0.2
        :class:`decimal.Decimal` is supported by converting to a string.

    .. versionchanged:: 2.0
        ``encoding`` will be removed in Flask 2.1.

    .. versionchanged:: 1.0.3
        ``app`` can be passed directly, rather than requiring an app
        context for configuration.
    """
if app is not None:
    _l_(22568)

    try:
        import warnings
        _l_(22565)

    except ImportError:
        pass

    warnings.warn(
        "The 'app' parameter is deprecated and will be removed in"
        " Flask 2.3. Call 'app.json.dumps' directly instead.",
        DeprecationWarning,
        stacklevel=2,
    )
    _l_(22566)
else:
    app = current_app
    _l_(22567)

if app:
    _l_(22570)

    aux = app.json.dumps(obj, **kwargs)
    _l_(22569)
    exit(aux)

kwargs.setdefault("default", _default)
_l_(22571)
aux = _json.dumps(obj, **kwargs)
_l_(22572)
exit(aux)

