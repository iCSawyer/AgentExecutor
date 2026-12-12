from l3.Runtime import _l_
if self._got_first_request:
    _l_(16261)

    raise AssertionError(
        f"The setup method '{f_name}' can no longer be called"
        " on the application. It has already handled its first"
        " request, any changes will not be applied"
        " consistently.\n"
        "Make sure all imports, decorators, functions, etc."
        " needed to set up the application are done before"
        " running it."
    )
    _l_(16260)

