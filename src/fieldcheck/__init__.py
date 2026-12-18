"""Synthetic-data analysis for teaching."""

from .core import ndvi, ndvi_value, summarize
from .io import read_csv
from .cli import main

__all__ = ["ndvi", "ndvi_value", "summarize", "read_csv", "main"]


# =============================================================================
# import core
# import io
# import cli
# 
# __all__ = ["core.ndvi", "core.ndvi_value", "core.summarize", "io.read_csv", "cli.main"]
# =============================================================================
