from l3.Runtime import _l_
pa_dtype = data_for_grouping.dtype.pyarrow_dtype
_l_(21048)
if pa.types.is_boolean(pa_dtype):
    _l_(21050)

    request.node.add_marker(
        pytest.mark.xfail(
            reason=f"{pa_dtype} only has 2 unique possible values",
        )
    )
    _l_(21049)
super().test_factorize(data_for_grouping)
_l_(21051)

