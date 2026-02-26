import pytest
import os
from click.testing import CliRunner
from main import cli


def test_cli_inplace_clean(tmp_path):
    # Create a dummy file with comments
    test_file = tmp_path / "test.py"
    test_file.write_text("x = 1  # comment\n# line comment\ny = 2")

    runner = CliRunner()
    result = runner.invoke(cli, [str(test_file)])

    assert result.exit_code == 0

    # Read the file back and verify comments are gone
    content = test_file.read_text()
    assert "# comment" not in content
    assert "# line comment" not in content
    assert "x = 1" in content
    assert "y = 2" in content
