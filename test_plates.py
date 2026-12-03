from plates import is_valid


def test_valid_plates():
    assert is_valid("CS50") == True
    assert is_valid("ECTO88") == True
    assert is_valid("AAA222") == True
    assert is_valid("HELLO") == True
    assert is_valid("AB") == True


def test_starts_with_two_letters():
    assert is_valid("50CS") == False
    assert is_valid("C5") == False
    assert is_valid("1ABC") == False
    assert is_valid("A") == False


def test_length():
    assert is_valid("") == False
    assert is_valid("CS50P2A") == False
    assert is_valid("HELLOWORLD") == False


def test_numbers_at_end():
    assert is_valid("AAA22A") == False
    assert is_valid("CS50P") == False
    assert is_valid("AB1C") == False


def test_first_number_not_zero():
    assert is_valid("CS05") == False
    assert is_valid("AAA0") == False
    assert is_valid("CS10") == True


def test_punctuation():
    assert is_valid("PI3.14") == False
    assert is_valid("CS 50") == False
    assert is_valid("AB-12") == False
    assert is_valid("HI!") == False
