from l3.Runtime import _l_
def import_to_orm(name, save=False, recurse=False):
    _l_(47)

    if recurse and not save:
        _l_(46)

        raise ValueError("save must be True if recurse is True")
        _l_(45)

