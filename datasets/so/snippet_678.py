from l3.Runtime import _l_
my_ordered_dict = json.loads(json_str, object_pairs_hook=collections.OrderedDict)
_l_(596)
try:
    import simplejson as json
    _l_(598)

except ImportError:
    pass
try:
    import ordereddict
    _l_(600)

except ImportError:
    pass

my_ordered_dict = json.loads(json_str, object_pairs_hook=ordereddict.OrderedDict)
_l_(601)

