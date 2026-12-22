"""Shared paths for the offline documentation tools."""

from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
DOCS = SCRIPTS.parent / 'docs'
DIST = SCRIPTS.parent / 'dist'
