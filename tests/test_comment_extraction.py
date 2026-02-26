import pytest
from src.parser import Parser, get_comments_list


def test_extract_full_line_comment():
    source = "# This is a comment\nx = 1"
    comments = get_comments_list(source)
    assert "# This is a comment" in comments


def test_extract_inline_comment():
    source = "x = 1  # inline comment"
    comments = get_comments_list(source)
    assert "# inline comment" in comments


def test_exclude_hash_in_string():
    source = "s = 'not a # comment'\n# actual comment"
    comments = get_comments_list(source)
    assert "# actual comment" in comments
    assert "not a # comment" not in "".join(comments)


def test_multiple_comments():
    source = "# comment 1\nx = 1\n# comment 2"
    comments = get_comments_list(source)
    assert len(comments) == 2
    assert "# comment 1" in comments
    assert "# comment 2" in comments
