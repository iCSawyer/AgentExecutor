from l3.Runtime import _l_
def test_exception():
    _l_(2769)

    with pytest.raises(Exception) as excinfo:
        _l_(2767)

        function_that_raises_exception()   
        _l_(2766)   
    assert str(excinfo.value) == 'some info' 
    _l_(2768) 

