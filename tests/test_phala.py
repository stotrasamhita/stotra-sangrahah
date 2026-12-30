import os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import phala


def test_every_quote_is_in_its_stotra(monkeypatch):
    monkeypatch.chdir(ROOT)
    rows, errors = phala.load()
    assert not errors
    assert rows
