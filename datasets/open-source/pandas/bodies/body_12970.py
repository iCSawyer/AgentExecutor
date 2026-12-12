# Test reading all sheet names by setting sheet_name to None,
# Ensure a dict is returned.
# See PR #9450
from l3.Runtime import _l_
basename = "test_multisheet"
_l_(16584)
dfs = pd.read_excel(basename + read_ext, sheet_name=None)
_l_(16585)
# ensure this is not alphabetical to test order preservation
expected_keys = ["Charlie", "Alpha", "Beta"]
_l_(16586)
tm.assert_contains_all(expected_keys, dfs.keys())
_l_(16587)
# Issue 9930
# Ensure sheet order is preserved
assert expected_keys == list(dfs.keys())
_l_(16588)

