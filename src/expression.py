"""
Модуль для преобразования списка токенов инфиксной нотации
в обратную польскую нотацию (RPN).
"""
import re
from .tokenizer import tokenize

class ExpressionParser():
    """
    Парсер для преобразования математических выражений в RPN.
    """
    OPERATORS = {
        "+": {'precedence': 1, 'associative': "left"},
        "-": {'precedence': 1, 'associative': "left"},
        "*": {'precedence': 2, 'associative': "left"},
        "/": {'precedence': 2, 'associative': "left"},
        "^": {'precedence': 3, 'associative': "right"},
        ">": {'precedence': 3, 'associative': "right"},
        "~": {'precedence': 3, 'associative': "right"},
        "`": {'precedence': 3, 'associative': "right"},
        "_": {'precedence': 3, 'associative': "right"}

    }

    @staticmethod
    def preprocess(expr: str) -> str:
        """Предварительная обработка строки выражения """
        replacements = {
            r'J\d+\(': lambda m: f'{m.group()[0]}({m.group()[1: -1]}, ',
            r'j\d+\(': lambda m: f'{m.group()[0]}({m.group()[1: -1]}, ',
        }

        for pattern, replacement in replacements.items():
            if callable(replacement):
                expr = re.sub(pattern, replacement, expr)
            else:
                expr = expr.replace(pattern, replacement)

        return expr

    @staticmethod
    def is_higher_precedence(top_op: dict, cur_op: dict) -> bool:
        """Проверяет, имеет ли оператор в стеке большший приоритет."""
        if top_op['type'] != "op":
            return False

        top_prec = ExpressionParser.OPERATORS[top_op['value']]['precedence']
        cur_prec = cur_op['precedence']

        if cur_op['associative'] == 'right':
            return top_prec > cur_prec
        return top_prec >= cur_prec

    @staticmethod
    def infix_to_rpn(tokens: list[dict]) -> list[dict]:
        """Преобразует токены из инфиксной формы в RPN

        Args:
            tokens: список токенов из tokenize()
        Returns:
             Список токенов в RPN
        Raises:
            ValueError: Если скобки или запятые некорректны
        """
        stack, rpn = [], []

        for token in tokens:
            ttype = token['type']

            if ttype in ("number", "var"):
                rpn.append(token)

            elif ttype == "func":
                stack.append(token)

            elif ttype == 'op':
                while stack and ExpressionParser.is_higher_precedence(stack[-1], ExpressionParser.OPERATORS[token['value']]):
                    rpn.append(stack.pop())

                stack.append(token)

            elif ttype == "comma":
                while stack and stack[-1]['type'] != "lparen":
                    rpn.append(stack.pop())

                if not stack:
                    raise ValueError(f'"{token["value"]}" outside a function or without "("')

            elif ttype == "lparen":
                stack.append(token)

            elif ttype == "rparen":
                while stack and stack[-1]['type'] != "lparen":
                    rpn.append(stack.pop())

                if not stack:
                    raise ValueError(f'"(" missing before "{token['value']}"')

                stack.pop()

                if stack and stack[-1]['type'] == "func":
                    rpn.append(stack.pop())

        while stack:
            token = stack.pop()
            if token['type'] == 'lparen':
                raise ValueError(f'the brackets are disbalanced')
            rpn.append(token)

        return rpn

    def parse(cls, expr: str) -> list[dict]:
        """Парсинг: обработка -> токенизация -> RPN

        Args:
            expr: Строка математичского выражения
        Returns:
            Список RPN токены
        """
        processed = cls.preprocess(expr)
        tokens = tokenize(processed)
        rpn = cls.infix_to_rpn(tokens)

        return rpn