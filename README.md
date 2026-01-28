# K-Valued Logic Calculator
Калькулятор для вычисления и анализа выражений многозначной логики (k-значной логики) 
с построением таблиц истинности.

## Поддерживаемые операции

Операция / Функции      | Название                                        |Вычисление
------------------------|-------------------------------------------------|---------------
x + y                   | Сумма по модулю                                 |(x + y) mod k
x - y                   | Разность по модулю                              |(k + x - y) mod k
x * y                   | Произведение по модулю                          |(x * y) mod k
x / y                   | Усеченная разность                              |(x - y) if x1 >= x2 else 0 
x ^ y                   | Возведение в степень по модулю                  |(x ** y) mod k
x \> y                  | Импликация                                      |(k-1 - x+y) if x >= y else (k - 1)
~x                      | Отрицание Лукашевича                            |(k-1 - x)
`x                      | Унарный минус                                   |(k - x)
_x                      | Отрицание Поста                                 |(x + 1) mod k
V(x, y)                 | Функция Вебба                                   |(max(x, y) + 1) mod k
ji(x)                   | Характеристическая ф-ия первого рода значения i |1 if x == i else 0
Ji(x)                   | Характеристическая ф-ия второго рода значения i |(k - 1) if x == i else 0
min(x, y)               | Максимум                                        |min(x, y)
max(x, y)               | Минимум                                         |max(x, y)

## Cтруктура проекта

```
k-valued-logic/
├── main.py                      # Демо программа с примерами
├── src/
│   ├── k_valued_math.py         # Основной движок
│   ├── evaluator.py             # Вычислитель выражений
│   ├── expression.py            # Парсер (инфиксная → RPN нотация)
│   ├── tokenizer.py             # Лексический анализ (токенизация)
│   └── truth_table.py           # Генератор таблиц истинности
├── .gitignore
└── README.md                    # Этот файл
```

## Пример использования

```python
from k_valued_math import MathEngine
from truth_table import TruthTableGenerator

# Инициализация для 3-значной логики
engine = MathEngine(mod=3)
gen = TruthTableGenerator(engine)

# Генерируем таблицу истинности
expr = "x1 + x2 * _x1"
result = gen.generate(expr)

# Форматируем и выводим
formatted = TruthTableGenerator.format_table(result)
print(formatted)

# Для 4-значной логики
engine4 = MathEngine(mod=4)
gen4 = TruthTableGenerator(engine4)
result4 = gen4.generate("x1 + x2")
print(TruthTableGenerator.format_table(result4))
```
