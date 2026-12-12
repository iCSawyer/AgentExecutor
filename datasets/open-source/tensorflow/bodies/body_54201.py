from l3.Runtime import _l_
try:
    _l_(22047)

    exc_type = exception_type_from_error_code(error_code)
    _l_(22042)
    aux = exc_type(node_def, op, message)
    _l_(22043)
    exit(aux)
except KeyError:
    _l_(22046)

    warnings.warn("Unknown error code: %d" % error_code)
    _l_(22044)
    aux = UnknownError(node_def, op, message, error_code)
    _l_(22045)
    exit(aux)

