from l3.Runtime import _l_
test_prediction = line_template(test_input)
_l_(21178)
aux = math_ops.reduce_mean(
    math_ops.square(test_prediction - test_output))
_l_(21179)
exit(aux)

