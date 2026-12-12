from l3.Runtime import _l_
"""Works like :func:`has_request_context` but for the application
    context.  You can also just do a boolean check on the
    :data:`current_app` object instead.

    .. versionadded:: 0.9
    """
aux = _cv_app.get(None) is not None
_l_(22962)
exit(aux)

