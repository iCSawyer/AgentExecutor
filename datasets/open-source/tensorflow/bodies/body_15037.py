from l3.Runtime import _l_
values = constant_op.constant(['a', 'b', 'c', 'd', 'e', 'f', 'g'])
_l_(21950)
row_starts = constant_op.constant([0, 2, 2, 5, 6], dtypes.int64)
_l_(21951)

rt = RaggedTensor.from_row_starts(values, row_starts, validate=False)
_l_(21952)
self.assertEqual(rt.dtype, dtypes.string)
_l_(21953)
self.assertEqual(rt.shape.as_list(), [5, None])
_l_(21954)
self.assertEqual(rt.ragged_rank, 1)
_l_(21955)

rt_values = rt.values
_l_(21956)
rt_row_starts = rt.row_starts()
_l_(21957)
rt_nrows = rt.nrows()
_l_(21958)

self.assertIs(rt_values, values)
_l_(21959)
self.assertAllEqual(rt_nrows, 5)
_l_(21960)
self.assertAllEqual(rt_row_starts, row_starts)
_l_(21961)
self.assertAllEqual(rt,
                    [[b'a', b'b'], [], [b'c', b'd', b'e'], [b'f'], [b'g']])
_l_(21962)

