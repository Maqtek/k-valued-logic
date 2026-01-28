"""
Модуль для токенизации математических  выражений.
"""
import re

PATTERN = re.compile(
    r'(?P<var>x\d+)|'
    r'(?P<number>\d+)|'
    r"(?P<op>\+|-|\/|\*|\^|~|>|_|')|"
    r'(?P<func>V|max|min|j|J)|'
    r'(?P<lparen>\()|'
    r'(?P<rparen>\))|'
    r'(?P<comma>,)|'
    r'(?P<unknown>\w+|\S)|'
)

def tokenize(expr : str) -> list[dict]:
    """Токенизирует строку математического выражения.

    Args:
        expr: Строка математического выражения

    Returns:
        Список токенов

    Raises:
        ValueError: найден неизвестный токен
    """
    tokens = []

    for match in PATTERN.finditer(expr):
        token = match_to_token(match)
        if token:
            tokens.append(token)

    unknown = [t for t in tokens if t['type'] == "unknown"]
    if unknown:
        raise ValueError(f"Invalid tokens found: {', '.join(t['value'] for t in unknown)}")

    return tokens

def match_to_token(match: re.Match) -> dict|None:
    """Преобразует regex match  в token."""
    for type_name, value in match.groupdict().items():
        if value:
            return {
                'type': type_name,
                'value': value,
            }
    return None


