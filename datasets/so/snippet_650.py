from l3.Runtime import _l_
try:
    import re
    _l_(357)

except ImportError:
    pass
line = re.sub(r"</?\[\d+>", "", line)
_l_(358)

line = re.sub(r"""
  (?x) # Use free-spacing mode.
  <    # Match a literal '<'
  /?   # Optionally match a '/'
  \[   # Match a literal '['
  \d+  # Match one or more digits
  >    # Match a literal '>'
  """, "", line)
_l_(359)

