import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from main import LINE

def test_gate():
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    assert LINE.strip()
    assert "expired" in LINE.lower()
    assert "log in" in LINE.lower()
