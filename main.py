import click
from importlib import metadata

# with open(Path(__file__).parent / "src" / "help.txt") as f:
# 	HELP = f.read()

try:
    __version__ = metadata.version("comment-clean")
except metadata.PackageNotFoundError:
    __version__ = "0.1.0"

@click.command()
@click.version_option(version=__version__,message=f"Comment Clean, version {__version__}")
def cli():
	pass

if __name__ == "__main__":
    cli()
