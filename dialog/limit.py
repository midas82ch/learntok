"""LT-017.1 · Ein gemeinsamer Rahmen für Konsole, Webzugang und Einladungen."""

LIMIT = 100


def valid_limit(value):
    return type(value) is int and 0 <= value <= LIMIT
