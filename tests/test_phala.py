import os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import phala


def test_every_quote_is_in_its_stotra(monkeypatch):
    monkeypatch.chdir(ROOT)
    rows, errors = phala.load()
    assert not errors
    assert rows


def test_parts_of_a_collection_are_named_separately(monkeypatch):
    monkeypatch.chdir(ROOT)
    t = {x['title'] for x in phala.load()[0] if 'NityaShloka' in x['ref']}
    assert 'श्रीतुलसीषोडशकनामस्तोत्रम्' in t and 'चिरञ्जीविस्तोत्रम्' in t
