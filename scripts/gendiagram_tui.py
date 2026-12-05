#!/usr/bin/env python
# pylint: disable=W,C,R

"""
Generate mermaid diagram source from a doorstop document tree. Now with a
click / tui console interface.
"""

import sys
from typing import List

import click
import doorstop
from trogon import tui

from ds2mermaid import __version__ as VERSION
from ds2mermaid import create_diagram


@tui()
@click.command()
@click.option('--verbose', '-v', is_flag=True, help="display more logging info")
@click.version_option(version=VERSION)
def cli(verbose: bool) -> None:
    out = create_diagram(verbose)
    click.echo(out)


if __name__ == "__main__":
    cli()
