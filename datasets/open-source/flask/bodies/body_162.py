from l3.Runtime import _l_
"""Loads a configuration from an environment variable pointing to
        a configuration file.  This is basically just a shortcut with nicer
        error messages for this line of code::

            app.config.from_pyfile(os.environ['YOURAPPLICATION_SETTINGS'])

        :param variable_name: name of the environment variable
        :param silent: set to ``True`` if you want silent failure for missing
                       files.
        :return: ``True`` if the file was loaded successfully.
        """
rv = os.environ.get(variable_name)
_l_(16597)
if not rv:
    _l_(16601)

    if silent:
        _l_(16599)

        aux = False
        _l_(16598)
        exit(aux)
    raise RuntimeError(
        f"The environment variable {variable_name!r} is not set"
        " and as such configuration could not be loaded. Set"
        " this variable and make it point to a configuration"
        " file"
    )
    _l_(16600)
aux = self.from_pyfile(rv, silent=silent)
_l_(16602)
exit(aux)

