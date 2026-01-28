"""
Модуль для генерации и отображения таблиц истинности
логических выражений в k-значной арифметике.
"""
from itertools import product
from .k_valued_math import MathEngine


class TruthTableGenerator:
    """
    Генератор таблиц истинности для логических выражений.
    """

    def __init__(self, math_engine: MathEngine):
        """
        Args:
            math_engine: Экземпляр MathEngine для вычисления выражений
        """
        self.engine = math_engine
        self.mod = math_engine.mod

    @staticmethod
    def _extract_variables(rpn_tokens: list[dict]) -> set[str]:
        """
        Извлекает все переменные из RPN токенов.

        Args:
            rpn_tokens: Список RPN токенов

        Returns:
            Множество имён переменных
        """
        variables = set()
        for token in rpn_tokens:
            if token['type'] == 'var':
                variables.add(token['value'])
        return variables

    def generate(self, expr: str) -> dict:
        """
        Генерирует таблицу истинности для выражения.

        Args:
            expr: Математическое выражение

        Returns:
            Словарь с информацией о таблице:
            {
                'expression': str,
                'variables': list[str],
                'mod': int,
                'table': list[dict],
                # каждая строка: {'var1': val, 'var2': val, 'result': val}
            }

        Raises:
            ValueError: Если выражение некорректно или переменные не совпадают
        """
        rpn = self.engine.parse(expr)

        # Извлекаем переменные из RPN
        variables = sorted(self._extract_variables(rpn))

        operations = []
        op_names = []

        # Генерируем все комбинации значений
        table = []

        for values in product(range(self.mod), repeat=len(variables)):
            var_dict = dict(zip(variables, values))

            # Вычисляем результат
            result = self.engine.evaluate(var_dict)


            steps = self.engine.evaluator.get_steps()

            if not table:
                for step in steps:
                    operations.append({
                        'id' : step['id'],
                        'operation' : step['operation'],
                    })
                    op_names.append(step['id'])


            # Добавляем строку в таблицу
            row = var_dict.copy()
            #
            for step in steps:
                row[step['id']] = step['result']
            #
            row['result'] = result
            table.append(row)

        return {
            'expression': expr,
            'variables': variables,
            'mod': self.mod,
            'operations': operations,
            'operation_names': op_names,
            'table': table
        }

    @staticmethod
    def format_table(truth_table: dict, max_width: int = 80) -> str:
        """
        Форматирует таблицу истинности в текстовый вид.

        Args:
            truth_table: Результат generate()
            max_width: Максимальная ширина вывода

        Returns:
            Форматированная строка с таблицей
        """
        expr = truth_table['expression']
        variables = truth_table['variables']
        mod = truth_table['mod']
        table = truth_table['table']
        operations = truth_table['operations']
        op_names = truth_table['operation_names']

        # Заголовок
        output = []
        output.append(f"Таблица истинности для выражения: {expr}")
        output.append(f"Модуль: {mod}, Переменные: {', '.join(variables)}")

        if operations:
            output.append("")
            output.append("Промежуточные операции:")
            for op in operations:
                output.append(f"  {op['id']}: {op['operation']}")
            output.append("")

        output.append("-" * max_width)

        # Форматируем заголовок таблицы
        header_parts = variables + op_names + ['Результат']
        col_width = max(10, (max_width - len(header_parts) - 3) // len(header_parts))
        col_width = min(col_width, 5)

        header = " | ".join(f"{var:^{col_width}}" for var in header_parts)
        output.append(header)
        output.append("-" * max_width)

        # Выводим строки таблицы
        for row in table:
            row_parts = ([str(row[var]) for var in variables])
            row_parts += [str(row[op_name]) for op_name in op_names]
            row_parts += [str(row['result'])]
            row_str = " | ".join(f"{val:^{col_width}}" for val in row_parts)
            output.append(row_str)

        output.append("-" * max_width)

        return "\n".join(output)

    @staticmethod
    def format_table_csv(truth_table: dict) -> str:
        """
        Форматирует таблицу истинности в CSV формат.

        Args:
            truth_table: Результат generate()

        Returns:
            CSV строка
        """
        variables = truth_table['variables']
        table = truth_table['table']

        lines = []
        # Заголовок
        header = ",".join(variables + ['result'])
        lines.append(header)

        # Строки данных
        for row in table:
            row_values = [str(row[var]) for var in variables] + [str(row['result'])]
            lines.append(",".join(row_values))

        return "\n".join(lines)