import math
import operator
from collections import deque

HISTORY_LIMIT = 50


class Calculator:
    def __init__(self):
        self.memory = 0.0
        self.history = deque(maxlen=HISTORY_LIMIT)
        self.last_result = None

    # --- Basic Operations ---

    def add(self, a, b):        return self._record(a, "+", b, a + b)
    def subtract(self, a, b):   return self._record(a, "-", b, a - b)
    def multiply(self, a, b):   return self._record(a, "*", b, a * b)

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return self._record(a, "/", b, a / b)

    def floor_divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return self._record(a, "//", b, a // b)

    def modulo(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot modulo by zero")
        return self._record(a, "%", b, a % b)

    # --- Power & Roots ---

    def power(self, base, exp):
        return self._record(base, "^", exp, base ** exp)

    def sqrt(self, a):
        if a < 0:
            raise ValueError("Cannot take square root of a negative number")
        result = math.sqrt(a)
        self._record_unary("sqrt", a, result)
        return result

    def cbrt(self, a):
        result = math.copysign(abs(a) ** (1 / 3), a)
        self._record_unary("cbrt", a, result)
        return result

    def nth_root(self, a, n):
        if n == 0:
            raise ValueError("Root degree cannot be zero")
        if a < 0 and n % 2 == 0:
            raise ValueError("Cannot take even root of a negative number")
        result = math.copysign(abs(a) ** (1 / n), a)
        return self._record(a, f"^(1/{n})", n, result)

    # --- Logarithms & Exponentials ---

    def log(self, a, base=10):
        if a <= 0:
            raise ValueError("Logarithm input must be positive")
        if base <= 0 or base == 1:
            raise ValueError("Logarithm base must be > 0 and != 1")
        result = math.log(a, base)
        self._record_unary(f"log{base}", a, result)
        return result

    def ln(self, a):
        if a <= 0:
            raise ValueError("Natural log input must be positive")
        result = math.log(a)
        self._record_unary("ln", a, result)
        return result

    def exp(self, a):
        result = math.exp(a)
        self._record_unary("exp", a, result)
        return result

    # --- Trigonometry (degrees) ---

    def sin(self, deg):
        result = math.sin(math.radians(deg))
        self._record_unary("sin", deg, result)
        return result

    def cos(self, deg):
        result = math.cos(math.radians(deg))
        self._record_unary("cos", deg, result)
        return result

    def tan(self, deg):
        if abs(math.cos(math.radians(deg))) < 1e-10:
            raise ValueError("tan is undefined at this angle")
        result = math.tan(math.radians(deg))
        self._record_unary("tan", deg, result)
        return result

    def asin(self, a):
        if not -1 <= a <= 1:
            raise ValueError("asin input must be in [-1, 1]")
        result = math.degrees(math.asin(a))
        self._record_unary("asin", a, result)
        return result

    def acos(self, a):
        if not -1 <= a <= 1:
            raise ValueError("acos input must be in [-1, 1]")
        result = math.degrees(math.acos(a))
        self._record_unary("acos", a, result)
        return result

    def atan(self, a):
        result = math.degrees(math.atan(a))
        self._record_unary("atan", a, result)
        return result

    def atan2(self, y, x):
        result = math.degrees(math.atan2(y, x))
        return self._record(y, "atan2", x, result)

    # --- Combinatorics ---

    def factorial(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("Factorial requires a non-negative integer")
        result = math.factorial(n)
        self._record_unary("!", n, result)
        return result

    def permutation(self, n, r):
        result = math.perm(int(n), int(r))
        return self._record(n, "P", r, result)

    def combination(self, n, r):
        result = math.comb(int(n), int(r))
        return self._record(n, "C", r, result)

    # --- Number Theory ---

    def gcd(self, a, b):
        result = math.gcd(int(a), int(b))
        return self._record(a, "gcd", b, result)

    def lcm(self, a, b):
        result = math.lcm(int(a), int(b))
        return self._record(a, "lcm", b, result)

    def absolute(self, a):
        result = abs(a)
        self._record_unary("abs", a, result)
        return result

    # --- Memory ---

    def memory_store(self, value):
        self.memory = value
        print(f"  [M] Stored {value} in memory")

    def memory_recall(self):
        print(f"  [M] Memory = {self.memory}")
        return self.memory

    def memory_add(self, value):
        self.memory += value
        print(f"  [M] Memory = {self.memory}")

    def memory_clear(self):
        self.memory = 0.0
        print("  [M] Memory cleared")

    # --- History ---

    def show_history(self):
        if not self.history:
            print("  No history yet.")
            return
        print("\n  --- Calculation History ---")
        for i, entry in enumerate(self.history, 1):
            print(f"  {i:>3}. {entry}")
        print()

    def clear_history(self):
        self.history.clear()
        print("  History cleared.")

    # --- Internal helpers ---

    def _record(self, a, op, b, result):
        self.last_result = result
        entry = f"{a} {op} {b} = {self._fmt(result)}"
        self.history.append(entry)
        return result

    def _record_unary(self, func, a, result):
        self.last_result = result
        entry = f"{func}({a}) = {self._fmt(result)}"
        self.history.append(entry)

    @staticmethod
    def _fmt(value):
        if isinstance(value, float) and value.is_integer() and abs(value) < 1e15:
            return int(value)
        if isinstance(value, float):
            return round(value, 10)
        return value


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

MENU = """
+------------------------------------------------+
|           ADVANCED CALCULATOR                  |
+------------------------------------------------+
|  BASIC              |  POWER & ROOTS           |
|  1.  Add            |  7.  Power (a^b)         |
|  2.  Subtract       |  8.  Square Root         |
|  3.  Multiply       |  9.  Cube Root           |
|  4.  Divide         |  10. Nth Root            |
|  5.  Modulo         +--------------------------|
|  6.  Floor Divide   |  LOGARITHMS              |
+---------------------+  11. Log (base 10)       |
|  TRIG (degrees)     |  12. Natural Log (ln)    |
|  14. sin            |  13. exp (e^x)           |
|  15. cos            +--------------------------|
|  16. tan            |  COMBINATORICS           |
|  17. asin           |  20. Factorial (n!)      |
|  18. acos           |  21. Permutation (nPr)   |
|  19. atan           |  22. Combination (nCr)   |
+---------------------+--------------------------|
|  NUMBER THEORY      |  MEMORY                  |
|  23. GCD            |  MS  Memory Store        |
|  24. LCM            |  MR  Memory Recall       |
|  25. Absolute       |  M+  Memory Add          |
+---------------------+--------------------------|
|  H   History        |  CH  Clear History       |
|  ANS Last answer    |  Q   Quit                |
+------------------------------------------------+
"""


def get_num(prompt, allow_int_only=False):
    while True:
        try:
            raw = input(f"  {prompt}: ").strip()
            if raw.lower() == "ans":
                return None  # signal to use last answer
            val = int(raw) if allow_int_only else float(raw)
            return val
        except ValueError:
            print("  Invalid number, try again.")


def get_two(calc, prompt_a="a", prompt_b="b"):
    a = get_num(prompt_a)
    if a is None:
        if calc.last_result is None:
            print("  No previous answer.")
            return None, None
        a = calc.last_result
        print(f"  Using ANS = {a}")
    b = get_num(prompt_b)
    if b is None:
        b = calc.last_result
        print(f"  Using ANS = {b}")
    return a, b


def get_one(calc, prompt="a"):
    a = get_num(prompt)
    if a is None:
        if calc.last_result is None:
            print("  No previous answer.")
            return None
        a = calc.last_result
        print(f"  Using ANS = {a}")
    return a


def run():
    calc = Calculator()
    print(MENU)

    ops = {
        "1":  ("Add",             lambda: calc.add(*get_two(calc))),
        "2":  ("Subtract",        lambda: calc.subtract(*get_two(calc))),
        "3":  ("Multiply",        lambda: calc.multiply(*get_two(calc))),
        "4":  ("Divide",          lambda: calc.divide(*get_two(calc))),
        "5":  ("Modulo",          lambda: calc.modulo(*get_two(calc))),
        "6":  ("Floor Divide",    lambda: calc.floor_divide(*get_two(calc))),
        "7":  ("Power",           lambda: calc.power(*get_two(calc, "base", "exponent"))),
        "8":  ("Square Root",     lambda: calc.sqrt(get_one(calc))),
        "9":  ("Cube Root",       lambda: calc.cbrt(get_one(calc))),
        "10": ("Nth Root",        lambda: calc.nth_root(get_one(calc, "a"), get_num("n (degree)"))),
        "11": ("Log base 10",     lambda: calc.log(get_one(calc))),
        "12": ("Natural Log",     lambda: calc.ln(get_one(calc))),
        "13": ("exp (e^x)",       lambda: calc.exp(get_one(calc))),
        "14": ("sin",             lambda: calc.sin(get_one(calc, "angle (deg)"))),
        "15": ("cos",             lambda: calc.cos(get_one(calc, "angle (deg)"))),
        "16": ("tan",             lambda: calc.tan(get_one(calc, "angle (deg)"))),
        "17": ("asin",            lambda: calc.asin(get_one(calc))),
        "18": ("acos",            lambda: calc.acos(get_one(calc))),
        "19": ("atan",            lambda: calc.atan(get_one(calc))),
        "20": ("Factorial",       lambda: calc.factorial(int(get_one(calc)))),
        "21": ("Permutation nPr", lambda: calc.permutation(*get_two(calc, "n", "r"))),
        "22": ("Combination nCr", lambda: calc.combination(*get_two(calc, "n", "r"))),
        "23": ("GCD",             lambda: calc.gcd(*get_two(calc))),
        "24": ("LCM",             lambda: calc.lcm(*get_two(calc))),
        "25": ("Absolute",        lambda: calc.absolute(get_one(calc))),
    }

    while True:
        choice = input("\n  Enter option (or M for menu): ").strip().upper()

        if choice == "Q":
            print("  Goodbye!")
            break
        elif choice == "M":
            print(MENU)
        elif choice == "H":
            calc.show_history()
        elif choice == "CH":
            calc.clear_history()
        elif choice == "ANS":
            if calc.last_result is not None:
                print(f"  Last result = {calc.last_result}")
            else:
                print("  No previous answer.")
        elif choice == "MS":
            v = get_one(calc, "value to store")
            if v is not None:
                calc.memory_store(v)
        elif choice == "MR":
            calc.memory_recall()
        elif choice == "M+":
            v = get_one(calc, "value to add to memory")
            if v is not None:
                calc.memory_add(v)
        elif choice == "MC":
            calc.memory_clear()
        elif choice in ops:
            name, fn = ops[choice]
            try:
                result = fn()
                if result is not None:
                    print(f"\n  Result: {calc._fmt(result)}")
            except (ValueError, ZeroDivisionError, OverflowError) as e:
                print(f"  Error: {e}")
        else:
            print("  Unknown option. Press M to show the menu.")


if __name__ == "__main__":
    run()
