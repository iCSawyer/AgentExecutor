from l3.Runtime import _l_
table = lookup_ops.index_table_from_tensor(
    vocabulary_list=("brain", "salad", "surgery"), num_oov_buckets=1)
_l_(21219)

if not context.executing_eagerly():
    _l_(21223)

    with self.assertRaises(errors_impl.OpError):
        _l_(21221)

        self.evaluate(
            table.lookup(constant_op.constant(("salad", "surgery", "tarkus"))))
        _l_(21220)
else:
    # Reinitializing a table in eager should work.
    table = lookup_ops.index_table_from_tensor(
        vocabulary_list=("brain", "salad", "surgery"), num_oov_buckets=1)
    _l_(21222)
self.evaluate(lookup_ops.tables_initializer())
_l_(21224)
ids = table.lookup(constant_op.constant(("salad", "surgery", "tarkus")))
_l_(21225)
self.assertAllEqual((1, 2, 3), self.evaluate(ids))
_l_(21226)

