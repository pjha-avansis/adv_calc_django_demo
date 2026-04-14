import math


def calculate(operation, a, b=None):
    """
    Perform a calculation. Returns (result, expression_string).
    Raises ValueError or ZeroDivisionError on invalid input.
    """
    a = float(a)
    if b is not None:
        b = float(b)

    match operation:
        # Basic
        case "add":
            return a + b, f"{_f(a)} + {_f(b)}"
        case "subtract":
            return a - b, f"{_f(a)} - {_f(b)}"
        case "multiply":
            return a * b, f"{_f(a)} * {_f(b)}"
        case "divide":
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return a / b, f"{_f(a)} / {_f(b)}"
        case "floor_divide":
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return a // b, f"{_f(a)} // {_f(b)}"
        case "modulo":
            if b == 0:
                raise ZeroDivisionError("Cannot modulo by zero")
            return a % b, f"{_f(a)} % {_f(b)}"

        # Power & Roots
        case "power":
            return a ** b, f"{_f(a)} ^ {_f(b)}"
        case "sqrt":
            if a < 0:
                raise ValueError("Cannot take square root of a negative number")
            return math.sqrt(a), f"sqrt({_f(a)})"
        case "cbrt":
            result = math.copysign(abs(a) ** (1 / 3), a)
            return result, f"cbrt({_f(a)})"
        case "nth_root":
            if b == 0:
                raise ValueError("Root degree cannot be zero")
            if a < 0 and b % 2 == 0:
                raise ValueError("Cannot take even root of a negative number")
            result = math.copysign(abs(a) ** (1 / b), a)
            return result, f"{_f(a)} ^ (1/{_f(b)})"

        # Logarithms
        case "log10":
            if a <= 0:
                raise ValueError("Logarithm input must be positive")
            return math.log10(a), f"log10({_f(a)})"
        case "ln":
            if a <= 0:
                raise ValueError("Natural log input must be positive")
            return math.log(a), f"ln({_f(a)})"
        case "exp":
            return math.exp(a), f"exp({_f(a)})"

        # Trigonometry (degrees)
        case "sin":
            return math.sin(math.radians(a)), f"sin({_f(a)}°)"
        case "cos":
            return math.cos(math.radians(a)), f"cos({_f(a)}°)"
        case "tan":
            if abs(math.cos(math.radians(a))) < 1e-10:
                raise ValueError("tan is undefined at this angle")
            return math.tan(math.radians(a)), f"tan({_f(a)}°)"
        case "asin":
            if not -1 <= a <= 1:
                raise ValueError("asin input must be in [-1, 1]")
            return math.degrees(math.asin(a)), f"asin({_f(a)})"
        case "acos":
            if not -1 <= a <= 1:
                raise ValueError("acos input must be in [-1, 1]")
            return math.degrees(math.acos(a)), f"acos({_f(a)})"
        case "atan":
            return math.degrees(math.atan(a)), f"atan({_f(a)})"

        # Combinatorics
        case "factorial":
            n = int(a)
            if n < 0:
                raise ValueError("Factorial requires a non-negative integer")
            return math.factorial(n), f"{n}!"
        case "permutation":
            return math.perm(int(a), int(b)), f"P({int(a)}, {int(b)})"
        case "combination":
            return math.comb(int(a), int(b)), f"C({int(a)}, {int(b)})"

        # Number theory
        case "gcd":
            return math.gcd(int(a), int(b)), f"gcd({int(a)}, {int(b)})"
        case "lcm":
            return math.lcm(int(a), int(b)), f"lcm({int(a)}, {int(b)})"
        case "absolute":
            return abs(a), f"|{_f(a)}|"

        case _:
            raise ValueError(f"Unknown operation: {operation}")


def _f(v):
    """Format a number: drop .0 for whole floats."""
    if isinstance(v, float) and v.is_integer():
        return int(v)
    return v
