import pytest
from app.versioning.hashing import normalize_text, compute_content_hash

def test_normalize_text():
    raw_text = "  This   is \n a \t text.  "
    expected = "this is a text."
    assert normalize_text(raw_text) == expected

def test_compute_content_hash():
    text1 = "Heading 1"
    text2 = "heading 1"
    text3 = "  Heading 1  "
    
    hash1 = compute_content_hash(text1)
    hash2 = compute_content_hash(text2)
    hash3 = compute_content_hash(text3)
    
    assert hash1 == hash2 == hash3
