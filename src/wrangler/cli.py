import argparse

from wrangler import __version__


def main(argv: list[str] | None = None) -> int:
    # argparse -> standard Python library for parsing command-line arguments
    # allows use of eg. wrangler --version
    parser = argparse.ArgumentParser( 
        prog="wrangler",
        description="A local-first AI agent for software development.",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    parser.parse_args(argv)

    print(f"LLM Wrangler v{__version__}")
    print("CLI Foundation")

    return 0