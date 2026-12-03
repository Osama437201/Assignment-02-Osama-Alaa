from bank import value


def test_hello():
    assert value("hello") == 0
    assert value("hello, Newman") == 0
    assert value("hello there") == 0


def test_h():
    assert value("hi") == 20
    assert value("hey") == 20
    assert value("How you doing?") == 20


def test_other():
    assert value("What's happening?") == 100
    assert value("Good morning") == 100
    assert value("yo") == 100


def test_case_insensitive():
    assert value("HELLO") == 0
    assert value("Hello") == 0
    assert value("HI") == 20
    assert value("H") == 20
    assert value("WHAT'S UP") == 100
