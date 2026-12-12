from l3.Runtime import _l_
filename = "<unknown>"
_l_(15543)
# typed-ast is needed because of feature version limitations in the builtin ast 3.8>
if sys.version_info >= (3, 8) and version >= (3,):
    _l_(15545)

    aux = ast.parse(src, filename, feature_version=version, type_comments=True)
    _l_(15544)
    exit(aux)

if _IS_PYPY:
    _l_(15550)

    # PyPy 3.7 doesn't support type comment tracking which is not ideal, but there's
    # not much we can do as typed-ast won't work either.
    if sys.version_info >= (3, 8):
        _l_(15548)

        aux = ast3.parse(src, filename, type_comments=True)
        _l_(15546)
        exit(aux)
    else:
        aux = ast3.parse(src, filename)
        _l_(15547)
        exit(aux)
else:
    aux = ast3.parse(src, filename, feature_version=version[1])
    _l_(15549)
    # Typed-ast is guaranteed to be used here and automatically tracks type
    # comments separately.
    exit(aux)

