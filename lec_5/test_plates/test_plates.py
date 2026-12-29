from plates import is_valid

def test_start_2_letter():
    assert is_valid("AB1234") == True
    assert is_valid("123456") == False

def test_max_6_min_2():
    assert is_valid("AB1234") == True
    assert is_valid("AB") == True
    assert is_valid("AB123456") == False

def test_num_in_mid():
    assert is_valid("AB1234") == True
    assert is_valid("AB12CD") == False
    assert is_valid("AB12C4") == False

def test_first_num_not_zero():
    assert is_valid("AB1234") == True
    assert is_valid("AB0123") == False

def test_no_punc():
    assert is_valid("AB1234") == True
    assert is_valid("AB!@34") == False
