from l3.Runtime import _l_
"""Updates the config like :meth:`update` ignoring items with
        non-upper keys.

        :return: Always returns ``True``.

        .. versionadded:: 0.11
        """
mappings: t.Dict[str, t.Any] = {}
_l_(19483)
if mapping is not None:
    _l_(19485)

    mappings.update(mapping)
    _l_(19484)
mappings.update(kwargs)
_l_(19486)
for key, value in mappings.items():
    _l_(19489)

    if key.isupper():
        _l_(19488)

        self[key] = value
        _l_(19487)
aux = True
_l_(19490)
exit(aux)

