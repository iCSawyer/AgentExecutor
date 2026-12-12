#: Optionally the import path for the Flask application.
from l3.Runtime import _l_
self.app_import_path = app_import_path
_l_(16661)
#: Optionally a function that is passed the script info to create
#: the instance of the application.
self.create_app = create_app
_l_(16662)
#: A dictionary with arbitrary data that can be associated with
#: this script info.
self.data: t.Dict[t.Any, t.Any] = {}
_l_(16663)
self.set_debug_flag = set_debug_flag
_l_(16664)
self._loaded_app: Flask | None = None
_l_(16665)

