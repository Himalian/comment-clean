import click
from importlib import metadata
from src.parser import get_comments_list, parse_extression

try:
    __version__ = metadata.version("comment-clean")
except metadata.PackageNotFoundError:
    __version__ = "0.1.0"

@click.command(help="Comment Clean, a tool to remove comments from source code.")
@click.version_option(version=__version__, message=f"Comment Clean, version {__version__}")
@click.argument("files", nargs=-1, required=True)
def cli(files):
    """Comment Clean CLI."""
    # parse line-range expressions
    for file_arg in files:
        if "#" in file_arg:
            try:
                filename, range_part = file_arg.split("#", 1)
                start_str, end_str = range_part.split("-")
                start, end = int(start_str), int(end_str)
                if start > end:
                    raise click.BadParameter("Invalid range: start must be less than or equal to end")
                
                click.echo(f"Cleaning line {start}-{end} in {filename}")
            except (ValueError, click.BadParameter, IndexError) as e:
                if isinstance(e, click.BadParameter):
                    raise e
                raise click.BadParameter(f"Invalid range format: {file_arg.split('#', 1)[1] if '#' in file_arg else file_arg}")
        else:
            click.echo(f"Cleaning {file_arg}")

if __name__ == "__main__":
    cli()
