#!/usr/bin/env python

"""
Generate mermaid diagram source from a doorstop document tree. Now with a
click / tui console interface.
"""

from typing import Optional

import click
from trogon import tui

from ds2mermaid import __version__ as VERSION
from ds2mermaid import create_diagram


@tui()
@click.command()
@click.option('--verbose', '-v', is_flag=True, help="display more logging info")
@click.version_option(version=VERSION)
def cli(verbose: bool = False) -> None:
    """
    Command line entry point for ``create_diagram`` using ``@click`` decorator.

    :param debug: verbosity flag
    """
    out = create_diagram(verbose)
    click.echo(out)


if __name__ == "__main__":
    cli()
