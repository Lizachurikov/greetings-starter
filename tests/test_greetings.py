from greetings import greet


def test_greet_with_name():
    assert greet("Liza") == "Hello, Liza!"


def test_greet_strips_whitespace():
    assert greet("  Liza  ") == "Hello, Liza!"


def test_greet_with_empty_name():
    assert greet("") == "Hello there!"


def test_greet_with_whitespace_only_name():
    assert greet("   ") == "Hello there!"
