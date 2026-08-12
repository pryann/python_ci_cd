
# test_character_count.py
import pytest
from pathlib import Path
from character_count import count_characters

def test_count_characters_valid_file(tmp_path):
    # Létrehozunk egy ideiglenes fájlt teszteléshez
    test_file = tmp_path / "test_file.txt"
    test_file.write_text("Hello World!")

    # A karakterek számának ellenőrzése
    assert count_characters(test_file) == 12

def test_count_characters_empty_file(tmp_path):
    # Létrehozunk egy üres ideiglenes fájlt
    test_file = tmp_path / "empty_file.txt"
    test_file.write_text("")

    # A karakterek számának ellenőrzése (0)
    assert count_characters(test_file) == 0

def test_count_characters_file_not_found():
    # Nem létező fájl ellenőrzése
    assert count_characters(Path("non_existent_file.txt")) == -1