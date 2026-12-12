from l3.Runtime import _l_
if isinstance(o, set):
    _l_(17981)

    aux = list(o)
    _l_(17980)
    exit(aux)
if isinstance(o, datetime.datetime):
    _l_(17983)

    aux = o.strftime(f"{self.DATE_FORMAT} {self.TIME_FORMAT}")
    _l_(17982)
    exit(aux)
if isinstance(o, datetime.date):
    _l_(17985)

    aux = o.strftime(self.DATE_FORMAT)
    _l_(17984)
    exit(aux)
if isinstance(o, datetime.time):
    _l_(17987)

    aux = o.strftime(self.TIME_FORMAT)
    _l_(17986)
    exit(aux)
if isinstance(o, decimal.Decimal):
    _l_(17989)

    aux = str(o)
    _l_(17988)
    exit(aux)
if isinstance(o, defer.Deferred):
    _l_(17991)

    aux = str(o)
    _l_(17990)
    exit(aux)
if is_item(o):
    _l_(17993)

    aux = ItemAdapter(o).asdict()
    _l_(17992)
    exit(aux)
if isinstance(o, Request):
    _l_(17995)

    aux = f"<{type(o).__name__} {o.method} {o.url}>"
    _l_(17994)
    exit(aux)
if isinstance(o, Response):
    _l_(17997)

    aux = f"<{type(o).__name__} {o.status} {o.url}>"
    _l_(17996)
    exit(aux)
aux = super().default(o)
_l_(17998)
exit(aux)

