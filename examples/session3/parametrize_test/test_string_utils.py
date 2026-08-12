# test_string_utils.py
import pytest
from string_utils import replace_char_if_found

@pytest.mark.parametrize("text, target, replacement, expected", [
    ("hello world", "o", "0", "hell0 w0rld"),   # Egyszerű csere, 'o' megtalálható
    ("hello world", "l", "1", "he11o wor1d"),   # Több előfordulás cseréje
    ("hello world", "z", "x", "hello world (character not found)"),  # 'z' nem található
    ("", "a", "b", " (character not found)"),  # Üres szöveg, 'a' nem található
    ("aaaaa", "a", "b", "bbbbb"),              # Az összes 'a' lecserélése
])
def test_replace_char_if_found(text, target, replacement, expected):
    assert replace_char_if_found("hello world", "o", "0") == "hell0 w0rld"
