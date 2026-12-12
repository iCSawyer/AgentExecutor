from l3.Runtime import _l_
try:
   import inspect
   _l_(2535)

except ImportError:
   pass

def foo():
   _l_(2537)

   print(inspect.stack()[0][3])
   _l_(2536)

