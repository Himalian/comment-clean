from click.testing import CliRunner
from main import cli

def test_clean_single_file_argument():
    runner = CliRunner()
    result = runner.invoke(cli, ["clean", "test.py"])
    assert result.exit_code == 0
    assert "Cleaning test.py" in result.output

def test_clean_multiple_file_arguments():
    runner = CliRunner()
    result = runner.invoke(cli, ["clean", "file1.py", "file2.py"])
    assert result.exit_code == 0
    assert "Cleaning file1.py" in result.output
    assert "Cleaning file2.py" in result.output
