from twttr import shorten


def test_lowercase():
    assert shorten("twitter") == "twttr"


def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"


def test_mixed_case():
    assert shorten("Twitter") == "Twttr"


def test_all_vowels():
    assert shorten("aeiouAEIOU") == ""


def test_no_vowels():
    assert shorten("rhythm") == "rhythm"


def test_numbers():
    assert shorten("CS50") == "CS50"
    assert shorten("a1e2i3") == "123"


def test_punctuation():
    assert shorten("What's your name?") == "Wht's yr nm?"
    assert shorten("Hello, World!") == "Hll, Wrld!"


def test_spaces():
    assert shorten("a e i o u") == "    "


def test_empty():
    assert shorten("") == ""
