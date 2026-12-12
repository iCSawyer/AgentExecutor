from l3.Runtime import _l_
try:
    import datetime
    _l_(1454)

except ImportError:
    pass

now = datetime.datetime.now()
_l_(1455)
price = 1200
_l_(1456)
currency = "INR"
_l_(1457)

with open("D:\\log.txt","a") as f:
    _l_(1459)

    f.write(f'Product sold at {currency} {price } on {str(now)}\n')
    _l_(1458)

