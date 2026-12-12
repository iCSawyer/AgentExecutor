from l3.Runtime import _l_
expected = (
    "Brief (suffix)\n\nWarning: Go away\nInstructions\n\nDocstring\n\n"
    "Args:\n  arg1: desc")
_l_(20940)
# No indent for main docstring
self._check("Brief\n\nDocstring\n\nArgs:\n  arg1: desc", expected)
_l_(20941)
# 2 space indent for main docstring, blank lines not indented
self._check("Brief\n\n  Docstring\n\n  Args:\n    arg1: desc", expected)
_l_(20942)
# 2 space indent for main docstring, blank lines indented as well.
self._check("Brief\n  \n  Docstring\n  \n  Args:\n    arg1: desc", expected)
_l_(20943)
# No indent for main docstring, first line blank.
self._check("\n  Brief\n  \n  Docstring\n  \n  Args:\n    arg1: desc",
            expected)
_l_(20944)
# 2 space indent, first line blank.
self._check("\n  Brief\n  \n  Docstring\n  \n  Args:\n    arg1: desc",
            expected)
_l_(20945)

