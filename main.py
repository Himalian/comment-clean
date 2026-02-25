import click
from importlib import metadata
from src.parser import get_comments_list, parse_extression

try:
    __version__ = metadata.version("comment-clean")
except metadata.PackageNotFoundError:
    __version__ = "0.1.0"

@click.group(help="Comment Clean, a tool to remove comments from source code.")
@click.version_option(version=__version__, message=f"Comment Clean, version {__version__}")
def cli():
    """Comment Clean CLI."""
    pass

@cli.command()
@click.argument("files", nargs=-1, required=True)
def clean(files):
    """Clean comments from files."""
	# parse line-range expressions
    for file_arg in files:
        if "#" in file_arg:
            try:
                # Use the parser's expression parsing (placeholder for now)
                # For now, we keep our manual split for demonstration until parser.py is implemented
                filename, range_part = file_arg.split("#", 1)
                start_str, end_str = range_part.split("-")
                start, end = int(start_str), int(end_str)
                if start > end:
                    raise click.BadParameter("Invalid range: start must be less than or equal to end")
                
                click.echo(f"Cleaning line {start}-{end} in {filename}")
                # Future: result = parse_extression(file_arg)
            except (ValueError, click.BadParameter) as e:
                if isinstance(e, click.BadParameter):
                    raise e
                raise click.BadParameter(f"Invalid range format: {file_arg.split('#', 1)[1] if '#' in file_arg else file_arg}")
        else:
            click.echo(f"Cleaning {file_arg}")

if __name__ == "__main__":
    cli()
