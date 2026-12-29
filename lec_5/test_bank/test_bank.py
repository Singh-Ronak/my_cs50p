from bank import value

def test_value_hello():
    assert value("hello") == 0
    assert value("HEllo") == 0
    assert value("HELLO") == 0
    
def test_value_start_h():
    assert value("hey") == 20
    assert value("hi") == 20
    assert value("How are you") == 20

def test_value_no_hello_or_start_h():
    assert value("ok") == 100
    assert value("Pic") == 100
    assert value("faaaaah") == 100

def test_value_with_punc_and_upper():
    assert value("FAAAAAAAAH!!!!") == 100

def test_value_case_insensitive():
    assert value("OK") == 100
    assert value("Ho ho ho") == 20
    assert value("blyAT") == 100
    assert value("My name is raj") == 100
    
def test_value_with_num():
    assert value("50 cent") == 100
