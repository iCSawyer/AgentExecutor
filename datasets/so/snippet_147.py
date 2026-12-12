from l3.Runtime import _l_
person = {'name': 'Mary', 'age': 25}
_l_(500)
one_year_later = {**person, 'age': 26}  # does not mutate person dict
_l_(501)  # does not mutate person dict

one_year_later = dict(person, age=26)
_l_(502)

