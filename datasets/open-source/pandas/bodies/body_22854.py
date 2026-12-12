from l3.Runtime import _l_
"""
    Wrapper for np.percentile that skips missing values, specialized to
    1-dimensional case.

    Parameters
    ----------
    values : array over which to find quantiles
    mask : ndarray[bool]
        locations in values that should be considered missing
    qs : np.ndarray[float64] of quantile indices to find
    na_value : scalar
        value to return for empty or all-null values
    interpolation : str

    Returns
    -------
    quantiles : scalar or array
    """
# mask is Union[ExtensionArray, ndarray]
values = values[~mask]
_l_(16603)

if len(values) == 0:
    _l_(16605)

    aux = np.full(len(qs), na_value)
    _l_(16604)
    # Can't pass dtype=values.dtype here bc we might have na_value=np.nan
    #  with values.dtype=int64 see test_quantile_empty
    # equiv: 'np.array([na_value] * len(qs))' but much faster
    exit(aux)
aux = np.percentile(
    values,
    qs,
    # error: No overload variant of "percentile" matches argument
    # types "ndarray[Any, Any]", "ndarray[Any, dtype[floating[_64Bit]]]"
    # , "Dict[str, str]"  [call-overload]
    **{np_percentile_argname: interpolation},  # type: ignore[call-overload]
)
_l_(16606)

exit(aux)

