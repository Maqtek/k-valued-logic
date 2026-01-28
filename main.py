"""
K-Valued Logic Calculator
"""

from src.k_valued_math import MathEngine
from src.truth_table import TruthTableGenerator


def main():
    print("=" * 60)
    print("K-Valued Logic Calculator")
    print("=" * 60)

# Пример 1:
    print("\n ПРИМЕР 1:")
    print("-" * 70)

    engine = MathEngine(mod=3)
    gen = TruthTableGenerator(engine)

    expr1 = "x1 + x2 * _x1"
    result1 = gen.generate(expr1)
    formatted1 = TruthTableGenerator.format_table(result1)
    print(formatted1)

    # Таблица истинности для выражения: x1 + x2 * _x1
    # Модуль: 3, Переменные: x1, x2
    #
    # Промежуточные операции:
    # op1: _x1
    # op2: x2 * op1
    # op3: x1 + op2
    #
    # ---------------------------------------
    # x1 | x2 | op1 | op2 | op3 | Результат
    # ---------------------------------------
    # 0 | 0 | 1 | 0 | 0 | 0
    # 0 | 1 | 1 | 1 | 1 | 1
    # ....

# Пример 2:
    print("\n ПРИМЕР 2:")
    print("-" * 70)

    expr2 = "J1(x1 + x2 * _x1) / x1"
    result2 = gen.generate(expr2)
    formatted2 = TruthTableGenerator.format_table(result2)
    print(formatted2)

    # Таблица истинности для выражения: J1(x1 + x2 * _x1) / x1
    # Модуль: 3, Переменные: x1, x2
    #
    # Промежуточные операции:
    # op1: _x1
    # op2: x2 * op1
    # op3: x1 + op2
    # op4: J(1, op3)
    # op5: op4 / x1
    #
    # ----------------------------------------------------
    # x1 | x2 | op1 | op2 | op3 | op4 | op5 | Результат
    # ----------------------------------------------------
    # 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0
    # 0 | 1 | 1 | 1 | 1 | 2 | 2 | 2
    # ...

# Пример 3:
    print("\n🔹 ПРИМЕР 3: С функцией max (mod=3)")
    print("-" * 70)

    expr3 = "max(x1 + x2, x1)"
    print(f"Выражение: {expr3}\n")
    result3 = gen.generate(expr3)
    formatted3 = TruthTableGenerator.format_table(result3)
    print(formatted3)

    # Таблица истинности для выражения: max(x1 + x2, x1)
    # Модуль: 3, Переменные: x1, x2
    #
    # Промежуточные операции:
    # op1: x1 + x2
    # op2: max(op1, x1)
    #
    # ----------------------------------
    # x1 | x2 | op1 | op2 | Результат
    # ----------------------------------
    # 0 | 0 | 0 | 0 | 0
    # 0 | 1 | 1 | 1 | 1
    # ...


# Пример 4:
    print("\n🔹 ПРИМЕР 4: 4-значная логика")
    print("-" * 70)

    engine4 = MathEngine(mod=4)
    gen4 = TruthTableGenerator(engine4)

    expr4 = "x1 + x2"
    print(f"Выражение: {expr4}\n")
    result4 = gen4.generate(expr4)
    formatted4 = TruthTableGenerator.format_table(result4)
    print(formatted4)

    # Таблица истинности для выражения: x1 + x2
    # Модуль: 4, Переменные: x1, x2
    #
    # Промежуточные операции:
    # op1: x1 + x2
    #
    # ---------------------------
    # x1 | x2 | op1 | Результат
    # ---------------------------
    # 0 | 0 | 0 | 0
    # 0 | 1 | 1 | 1
    # 0 | 2 | 2 | 2
    # 0 | 3 | 3 | 3
    # 1 | 0 | 1 | 1
    # ...

if __name__ == "__main__":
    main()