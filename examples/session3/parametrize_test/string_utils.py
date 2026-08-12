def replace_char_if_found(text: str, target: str, replacement: str) -> str:
    """
    Lecseréli a szövegben minden előforduló `target` karaktert a `replacement` karakterre,
    ha a `target` karakter megtalálható a szövegben. Ha a `target` karakter nem található,
    hozzáad egy megjegyzést a szöveghez.

    Args:
        text (str): A szöveg, amelyben a cserét végezzük.
        target (str): A lecserélendő karakter.
        replacement (str): A karakter, amelyre cserélünk.

    Returns:
        str: A módosított szöveg, vagy a szöveg egy megjegyzéssel kiegészítve.
    """
    if target in text:
        return text.replace(target, replacement)
    else:
        return text + " (character not found)"