"""Smoke test for packaging and supported API usage (does not require relate to import)."""
from pathlib import Path

def test_files_present():
    root=Path(__file__).resolve().parents[1]
    assert (root/'app.py').is_file()
    assert (root/'graph.py').is_file()
    assert 'relate.connect' in (root/'graph.py').read_text()
