def divide(a: int, b: int) -> float:
    """
    Két szám hányadosa.

    Args:
        a (int): Az osztandó szám.
        b (int): Az osztó szám.

    Returns:
        float: Az eredmény.

    Raises:
        ZeroDivisionError: Ha a b értéke 0.
    """
    if b == 0:
        raise ZeroDivisionError("Nem lehet nullával osztani.")
    return a / b