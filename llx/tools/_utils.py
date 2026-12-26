"""
Shared utilities for tools sub-package.
Eliminates repeated CLI boilerplate across managers.
"""

from ..utils.cli_main import cli_main as cli_main

__all__ = ["cli_main"]
