from l3.Runtime import _l_
"""Perform stability and equivalence checks.

    Raise AssertionError if source and destination contents are not
    equivalent, or if a second pass of the formatter would format the
    content differently.
    """
assert_equivalent(src_contents, dst_contents)
_l_(16405)
assert_stable(src_contents, dst_contents, mode=mode)
_l_(16406)

