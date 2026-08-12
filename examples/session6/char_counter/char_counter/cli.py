
import sys

def count_characters(file_path: str) -> int:
    """
    Megszámolja a karakterek számát a megadott fájlban.

    Args:
        file_path (str): Az input fájl útvonala.

    Returns:
        int: A fájlban található karakterek száma.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            return len(content)
    except FileNotFoundError:
        print(f"Hiba: A megadott fájl '{file_path}' nem található.")
        return 0

def main():
    if len(sys.argv) < 2:
        print("Használat: mycli <fájlnév>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    char_count = count_characters(file_path)
    print(f"A '{file_path}' fájlban található karakterek száma: {char_count}")