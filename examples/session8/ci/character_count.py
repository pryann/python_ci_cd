
import sys
from pathlib import Path


def count_characters(file_path: Path):
    try:
        with open(file_path, 'r') as current_file:
            text = current_file.read()
            char_count = len(text)
            return char_count
    except FileNotFoundError:
        return -1


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Használat: python character_count.py <fájl_útvonal>')
        sys.exit(1)

    file_path = sys.argv[1]
    result = count_characters(Path(file_path))
    if result == -1:
        print('A fájl nem található.')
    else:
        print(f'Karakterek száma: {result}')
