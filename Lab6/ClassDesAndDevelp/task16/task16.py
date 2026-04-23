class MathFunction:
    def __init__(self, action):
        self.action = action
    def __call__(self, x):
        return self.action(x)

class FunctionManager:
    def __init__(self):
        self.funcs = {
            "x": MathFunction(lambda x: x),
            "sqrt_fun": MathFunction(lambda x: x**0.5)
        }
        self.ops = {
            "+": lambda a, b: lambda x: a(x) + b(x),
            "-": lambda a, b: lambda x: a(x) - b(x),
            "*": lambda a, b: lambda x: a(x) * b(x),
            "/": lambda a, b: lambda x: a(x) / b(x)
        }

    def _get_operand(self, token):
        try:
            val = float(token)
            return lambda x: val
        except ValueError:
            return self.funcs[token]

    def execute(self, command):
        parts = command.split()
        if parts[0] == "define":
            name, f1_name, op_sym, f2_name = parts[1], parts[2], parts[3], parts[4]
            f1, f2 = self._get_operand(f1_name), self._get_operand(f2_name)
            self.funcs[name] = MathFunction(self.ops[op_sym](f1, f2))
        
        elif parts[0] == "calculate":
            f = self.funcs[parts[1]]
            results = [f(float(x)) for x in parts[2:]]
            print(*(f"{r:g}" for r in results))


manager = FunctionManager()
import sys
for line in sys.stdin:
    if line.strip(): manager.execute(line.strip())
