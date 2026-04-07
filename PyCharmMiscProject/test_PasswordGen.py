import string
from PasswordGen import generate_password

def test_length():
    assert 100 ==len(generate_password(100,True,True,True))

def test_lowercase():
    assert all (c in string.ascii_lowercase for c in generate_password(100,False,False,False))

def test_uppercase():
    assert any (c in string.ascii_uppercase for c in generate_password(100,True,False,False))

def test_numbers():
    assert any (c in string.digits for c in generate_password(100,False,True,False))

def test_symbols():
    assert any (c in string.ascii_letters for c in generate_password(100,False,False,True))

def test_str():
    assert type(generate_password(100,False,False,False)) == str