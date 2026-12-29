import twttr

def test_shorten_lower():
    assert twttr.shorten("ronak") == "rnk"
    assert twttr.shorten("amit") == "mt"
    assert twttr.shorten("raj") == "rj"

def test_shorten_upper():
    assert twttr.shorten("RONAK") == "RNK"
    assert twttr.shorten("AMIT") == "MT"
    assert twttr.shorten("RAJVEER") == "RJVR"

def test_shorten_mixed():
    assert twttr.shorten("ROnak") == "Rnk"
    assert twttr.shorten("AMit") == "Mt"
    assert twttr.shorten("RAJveer") == "RJvr"

def test_shorten_nums():
    assert twttr.shorten("1233") == "1233"

def test_shorten_punc():
    assert twttr.shorten("abc!") == "bc!"
