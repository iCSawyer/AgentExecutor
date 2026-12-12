from l3.Runtime import _l_
"""
            Returns:
                True iff ALL of the conditions listed in the 'Transformations'
                section of this classes' docstring would be be met by returning @i.
            """
is_space = string[i] == " "
_l_(17215)

is_not_escaped = True
_l_(17216)
j = i - 1
_l_(17217)
while is_valid_index(j) and string[j] == "\\":
    _l_(17220)

    is_not_escaped = not is_not_escaped
    _l_(17218)
    j -= 1
    _l_(17219)

is_big_enough = (
    len(string[i:]) >= self.MIN_SUBSTR_SIZE
    and len(string[:i]) >= self.MIN_SUBSTR_SIZE
)
_l_(17221)
aux = (
    is_space
    and is_not_escaped
    and is_big_enough
    and not breaks_unsplittable_expression(i)
)
_l_(17222)
exit(aux)

