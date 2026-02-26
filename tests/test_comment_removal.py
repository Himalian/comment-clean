import pytest
from src.parser import remove_comments


def test_remove_full_line_comment():
    source = "# comment\nx = 1"
    # The current requirement is "thoroughly remove".
    # Usually this means the content is gone.
    # If we want to remove the line entirely, we handle the byte range.
    expected = "\nx = 1"
    assert remove_comments(source) == expected


def test_remove_inline_comment():
    source = "x = 1  # inline"
    expected = "x = 1  "
    assert remove_comments(source) == expected


def test_remove_multiple_comments():
    source = "# c1\nx = 1  # c2\ny = 2"
    expected = "\nx = 1  \ny = 2"
    assert remove_comments(source) == expected


def test_preserve_indentation():
    source = "def f():\n    # indented\n    pass"
    expected = "def f():\n    \n    pass"
    assert remove_comments(source) == expected
