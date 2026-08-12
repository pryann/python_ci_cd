import sys

def count_words(file_path: str) -> int:
    """
    Megszámolja a szavak számát a megadott fájlban.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            return len(content.split())
    except FileNotFoundError:
        print(f"Hiba: A megadott fájl '{file_path}' nem található.")
        return 0

def main():
    if len(sys.argv) < 2:
        print("Használat: cli_app <fájlnév>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    word_count = count_words(file_path)
    print(f"A '{file_path}' fájlban {word_count} szó található.")
    
if __name__ == "__main__":
    main()