from l3.Runtime import _l_
"""The Jinja loader for this object's templates. By default this
        is a class :class:`jinja2.loaders.FileSystemLoader` to
        :attr:`template_folder` if it is set.

        .. versionadded:: 0.5
        """
if self.template_folder is not None:
    _l_(15685)

    aux = FileSystemLoader(os.path.join(self.root_path, self.template_folder))
    _l_(15683)
    exit(aux)
else:
    aux = None
    _l_(15684)
    exit(aux)

