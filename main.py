import click
import os
from importlib import metadata
from src.parser import get_comments_list, parse_extression, remove_comments

try:
    __version__ = metadata.version("comment-clean")
except metadata.PackageNotFoundError:
    __version__ = "0.1.0"


@click.command(help="Comment Clean, a tool to remove comments from source code.")
@click.version_option(
    version=__version__, message=f"Comment Clean, version {__version__}"
)
@click.argument("files", nargs=-1, required=True)
def cli(files):
    """Comment Clean CLI."""
    for file_arg in files:
        if "#" in file_arg:
            # Range-based cleaning (Placeholder for now, implementation in later tracks)
            try:
                filename, range_part = file_arg.split("#", 1)
                # For now, just print what would happen
                click.echo(f"Cleaning range in {filename} (Range support coming soon)")
            except Exception as e:
                raise click.BadParameter(f"Invalid range format: {file_arg}")
        else:
            # Default full-file cleaning
            if not os.path.exists(file_arg):
                click.echo(f"Error: File {file_arg} not found.", err=True)
                continue

            try:
                with open(file_arg, "r", encoding="utf-8") as f:
                    content = f.read()

                cleaned_content = remove_comments(content)

                with open(file_arg, "w", encoding="utf-8") as f:
                    f.write(cleaned_content)

                click.echo(f"Successfully cleaned {file_arg}")
            except Exception as e:
                click.echo(f"Error cleaning {file_arg}: {str(e)}", err=True)


if __name__ == "__main__":
    cli()
