from l3.Runtime import _l_
aux = sparse_tensor.SparseTensor(
    indices=[[0, 0], [1, 2]],
    values=constant_op.constant([1, 2], dtype=dtypes.int64),
    dense_shape=[3, 4])
_l_(15946)
exit(aux)

