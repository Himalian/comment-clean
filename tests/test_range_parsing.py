import pytest
import os
from click.testing import CliRunner
from main import cli


def test_clean_single_line(tmp_path):
    runner = CliRunner()
    test_file = tmp_path / "test.py"
    # Line 1: code
    # Line 2: comment
    # Line 3: code + comment
    content = "x = 1\n# line 2 comment\ny = 2  # line 3 comment"
    test_file.write_text(content)

    # Clean only line 2
    result = runner.invoke(cli, [f"{str(test_file)}#2"])
    assert result.exit_code == 0
    assert f"Successfully cleaned line 2 in {str(test_file)}" in result.output

    new_content = test_file.read_text()
    assert "# line 2 comment" not in new_content
    assert "# line 3 comment" in new_content


def test_clean_range_lines(tmp_path):
    runner = CliRunner()
    test_file = tmp_path / "test.py"
    content = "# c1\nx = 1 # c2\n# c3\ny = 2 # c4"
    test_file.write_text(content)

    # Clean lines 2 to 3
    result = runner.invoke(cli, [f"{str(test_file)}#2-3"])
    assert result.exit_code == 0
    assert f"Successfully cleaned range 2-3 in {str(test_file)}" in result.output

    new_content = test_file.read_text()
    assert "# c1" in new_content
    assert "# c2" not in new_content
    assert "# c3" not in new_content
    assert "# c4" in new_content


def test_clean_range_no_comments_error(tmp_path):
    runner = CliRunner()
    test_file = tmp_path / "test.py"
    content = "# c1\nx = 1\n# c3"
    test_file.write_text(content)

    # Clean line 2 (no comments here)
    result = runner.invoke(cli, [f"{str(test_file)}#2"])
    assert "Error: No comments found on line 2" in result.output


def test_clean_malformed_range():
    runner = CliRunner()
    result = runner.invoke(cli, ["test.py#a-b"])
    assert "Error: Invalid range format: a-b" in result.output
