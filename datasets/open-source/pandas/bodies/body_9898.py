from l3.Runtime import _l_
compare_func = partial(scoreatpercentile, per=q)
_l_(18091)
win = 25
_l_(18092)
ser = series[::2].resample("B").mean()
_l_(18093)
series_result = ser.rolling(window=win, min_periods=10).quantile(q)
_l_(18094)
last_date = series_result.index[-1]
_l_(18095)
prev_date = last_date - 24 * offsets.BDay()
_l_(18096)

trunc_series = series[::2].truncate(prev_date, last_date)
_l_(18097)
tm.assert_almost_equal(series_result[-1], compare_func(trunc_series))
_l_(18098)

