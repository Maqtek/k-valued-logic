"""
Модуль для вычисления выражений в обратной польской нотации (RPN)
"""

class ExpressionEvaluator:
    """
    Вычислитель для RPN выражений в k-значной арифметике
    """
    def __init__(self, rpn : list[dict], mod: int):
        """
        Args:
            rpn: Список токенов в RPN
            mod: Модуль для k-значной арифметики
        """
        self.rpn = rpn
        self.mod = mod
        #
        self.op_counter = 0
        #
        self.operators = {
            "+": {"args": 2, "evaluate": lambda x, y: (x+y) % self.mod},
            "*": {"args": 2, "evaluate": lambda x, y: (x*y) % self.mod},
            "-": {"args": 2, "evaluate": lambda x, y: (x - y)  if x >= y else self.mod-(y-x)},
            "/": {"args": 2, "evaluate": lambda x, y: (x - y) if x >= y else 0},
            "^": {"args": 2, "evaluate": lambda x, y: (x ** y) % self.mod},
            ">": {"args": 2, "evaluate": lambda x, y: (self.mod-1) - x+y if x >= y else self.mod-1},
            "~": {"args": 1, "evaluate": lambda x: (self.mod-1) - x},
            "'": {"args": 1, "evaluate": lambda x: (self.mod-x) if x > 0 else 0},
            "_": {"args": 1, "evaluate": lambda x: (x+1) % self.mod},
        }
        self.functions = {
            "V": {"args": 2, "evaluate": lambda x, y: (max(x, y) + 1) % self.mod},
            "j": {"args": 2, "evaluate": lambda x, y: 1 if x == y else 0},
            "J": {"args": 2, "evaluate": lambda x, y: (self.mod-1) if x == y else 0},
            "min" : {"args": 2, "evaluate": lambda x, y: min(x, y)},
            "max": {"args": 2, "evaluate": lambda x, y: max(x, y)},
        }

    def evaluate(self, variables: dict[str, int]) -> int:
        """Вычисляет RPN выражение с заданными значениями переменных.

        Args:
            variables: Словарь {имя_переменной: значение}

        Returns:
            Результат вычисления (целое число)

        Raises:
            KeyError: Переменная не найдена
            ValueError: Стек некорректен
        """
        stack = []
        stack_names = []
        self.steps = []
        self.op_counter = 0

        for token in self.rpn:
            ttype = token['type']
            tvalue = token['value']

            if ttype == "number":
                value = int(tvalue) % self.mod
                stack.append(value)
                stack_names.append(str(value))

            elif ttype == "var":
                if tvalue not in variables:
                    raise KeyError(f"Variable '{tvalue}' not found in variables")
                stack.append(variables[tvalue])
                stack_names.append(tvalue)

            elif ttype == "op":
                self._evaluate_operator(tvalue, stack, stack_names)

            elif ttype == "func":
                self._evaluate_function(tvalue, stack, stack_names)

        if len(stack) != 1:
            raise ValueError(f"Invalid RPN: stack has {len(stack)} elements, expected 1")

        return stack[0]

    def _evaluate_operator(self, op_name: str, stack: list, stack_names: list) -> None:
        """Применяет оператор к верхним элементам стека."""
        if op_name not in self.operators:
            raise ValueError(f"Unknown operator: {op_name}")

        op = self.operators[op_name]
        n = op["args"]

        if len(stack) < n:
            raise ValueError(f"Operator '{op_name}' requires {n} args, but stack has {len(stack)}")

        args = stack[-n:]
        args_names = stack_names[-n:]
        del stack[-n:]
        del stack_names[-n:]

        result = op['evaluate'](*args)
        stack.append(result)

        self.op_counter += 1
        op_id = f"op{self.op_counter}"

        operation_str = self.get_operation_str(op_name, args_names)
        #operation_str = f"{op_name}({f' {op_name} '.join(args_names)})"
        stack_names.append(op_id)

        self.steps.append({
            'id': op_id,
            'operation': operation_str,
            'operands': args,
            'result': result,
            'stack_after': stack.copy()
        })

    def _evaluate_function(self, func_name: str, stack: list, stack_names: list) -> None:
        """Применяет функцию к верхним элементам стека."""
        if func_name not in self.functions:
            raise ValueError(f"Unknown function: {func_name}")

        func = self.functions[func_name]
        n = func["args"]

        if len(stack) < n:
            raise ValueError(f"Function '{func_name}' requires {n} args, but stack has {len(stack)}")

        args = stack[-n:]
        args_names = stack_names[-n:]
        del stack[-n:]
        del stack_names[-n:]

        result = func['evaluate'](*args)
        stack.append(result)

        self.op_counter += 1
        op_id = f"op{self.op_counter}"

        operation_str = self.get_operation_str(func_name, args_names)
        stack_names.append(op_id)

        self.steps.append({
            'id': op_id,
            'operation': operation_str,
            'operands': args,
            'result': result,
            'stack_after': stack.copy()
        })

    def get_operation_str(self, name, args) -> str:
        args_amt = len(args)
        if name in self.operators:
            if args_amt > 1:
                operation_str = f"{f' {name} '.join(args)}"
            else:
                operation_str = f"{name}{args[0]}"

            return operation_str

        elif name in self.functions:
            operation_str = f"{name}({f', '.join(args)})"

            return operation_str

    def get_steps(self) -> list[dict]:
        return self.steps

