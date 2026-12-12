from l3.Runtime import _l_
def filter_by(self, **kwargs):
    _l_(2924)

    aux = self.filter(sql.and_(**kwargs))
    _l_(2923)
    return aux

session.query(db.users).filter_by(name='Joe', surname='Dodson')
_l_(2925)

session.query(db.users).filter(or_(db.users.name=='Ryan', db.users.country=='England'))
_l_(2926)

session.query(db.users).filter((db.users.name=='Ryan') | (db.users.country=='England'))
_l_(2927)

Users.query.get(123)
_l_(2928)
# And even by a composite PK
Users.query.get(123, 321)
_l_(2929)

