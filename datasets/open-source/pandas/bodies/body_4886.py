from l3.Runtime import _l_
ser = Series([b"abcd,\xc3\xa0".decode("utf-8")], dtype=any_string_dtype)
_l_(21201)
expected = Series([b"abcd, \xc3\xa0".decode("utf-8")], dtype=any_string_dtype)
_l_(21202)
pat = re.compile(r"(?<=\w),(?=\w)", flags=re.UNICODE)
_l_(21203)
with tm.maybe_produces_warning(
    PerformanceWarning, any_string_dtype == "string[pyarrow]"
):
    _l_(21205)

    result = ser.str.replace(pat, ", ", regex=True)
    _l_(21204)
tm.assert_series_equal(result, expected)
_l_(21206)

