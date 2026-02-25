import pytest
from click.testing import CliRunner
from main import cli

def test_clean_range_pattern():
    runner = CliRunner()
    # Test valid range pattern
    result = runner.invoke(cli, ["clean", "test.py#10-20"])
    assert "Cleaning line 10-20 in test.py" in result.output

def test_clean_malformed_range():
    runner = CliRunner()
    # Test invalid range (not numbers)
    result = runner.invoke(cli, ["clean", "test.py#a-b"])
    assert result.exit_code != 0
    assert "Invalid range format" in result.output

def test_clean_invalid_range_values():
    runner = CliRunner()
    # Test invalid range values (start > end)
    result = runner.invoke(cli, ["clean", "test.py#20-10"])
    assert result.exit_code != 0
    assert "Invalid range: start must be less than or equal to end" in result.output
