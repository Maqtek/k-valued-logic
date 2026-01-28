"""
Главный модуль для работы с математическими выражениями в k-значной арифметике.
Объединяет парсинг, обработку и вычисление.
"""
from .expression import ExpressionParser
from .evaluator import ExpressionEvaluator

class MathEngine:
    """
    Единый интерфейс для работы с математическими выражениями в k-значной арифметике.
    """
    def __init__(self, mod: int = 2):
        """
        Args:
            mod: Модуль для k-значной арифметики
        """
        self.mod = mod
        self.parser = ExpressionParser()
        self._last_rpn = None

    def parse_and_evaluate(self, expr: str, variables: dict[str, int]) -> int:
        """Полная цепочка: парсинг выражения и его вычисление.

        Args:
            expr: Строка математического выражения
            variables: Словарь {имя_переменной: значение}

        Returns:
            Результат вычисления
        """
        rpn = self.parse(expr)
        self.evaluator = ExpressionEvaluator(rpn, self.mod)

        return self.evaluator.evaluate(variables)

    def parse(self, expr: str) -> list[dict]:
        """Только парсинг без вычисления.

        Args:
            expr: Строка выражения

        Returns:
            RPN токены
        """
        rpn = self.parser.parse(expr)
        self._last_rpn = rpn
        return rpn

    def evaluate(self, variables: dict[str, int]) -> int:
        """Вычисляет уже спарсенное выражение.

        Args:
            variables: Словарь переменных

        Returns:
            Результат

        Raises:
            RuntimeError: Если парсинг не был выполнен перед вычислением
        """
        if self._last_rpn is None:
            raise RuntimeError("No expression parsed yet. Call parse() first.")

        self.evaluator = ExpressionEvaluator(self._last_rpn, self.mod)

        return self.evaluator.evaluate(variables)

    def get_rpn_tokens(self) -> list[dict]:
        """Получить текущие RPN токены."""
        if self._last_rpn is None:
            raise RuntimeError("No expression parsed yet. Call parse() first.")
        return self._last_rpn

