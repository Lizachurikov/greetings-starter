from greetings import greet


def test_greet_with_name():
    assert greet("Liza") == "Hello, Liza!"


def test_greet_strips_whitespace():
    assert greet("  Liza  ") == "Hello, Liza!"
