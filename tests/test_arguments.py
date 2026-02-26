import pytest
import os
from click.testing import CliRunner
from main import cli


def test_clean_single_file_argument(tmp_path):
    runner = CliRunner()
    test_file = tmp_path / "test.py"
    test_file.write_text("x = 1")

    result = runner.invoke(cli, [str(test_file)])
    assert result.exit_code == 0
    assert f"Successfully cleaned {str(test_file)}" in result.output


def test_clean_multiple_file_arguments(tmp_path):
    runner = CliRunner()
    file1 = tmp_path / "file1.py"
    file2 = tmp_path / "file2.py"
    file1.write_text("x = 1")
    file2.write_text("y = 2")

    result = runner.invoke(cli, [str(file1), str(file2)])
    assert result.exit_code == 0
    assert f"Successfully cleaned {str(file1)}" in result.output
    assert f"Successfully cleaned {str(file2)}" in result.output
