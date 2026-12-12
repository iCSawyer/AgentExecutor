from l3.Runtime import _l_
try:
    from datetime import datetime
    _l_(1461)

except ImportError:
    pass
unixtime = int('1284101485')
_l_(1462)

# Print with local time
print(datetime.fromtimestamp(unixtime).strftime('%Y-%m-%d %H:%M:%S'))
_l_(1463)

# Print with UTC time
print(datetime.utcfromtimestamp(unixtime).strftime('%Y-%m-%d %H:%M:%S'))
_l_(1464)

