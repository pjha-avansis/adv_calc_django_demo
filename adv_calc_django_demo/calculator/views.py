from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .engine import calculate as calc_engine

HISTORY_LIMIT = 50

BINARY_OPS = {
    "add", "subtract", "multiply", "divide", "floor_divide", "modulo",
    "power", "nth_root", "permutation", "combination", "gcd", "lcm",
}


def index(request):
    history = request.session.get("history", [])
    memory = request.session.get("memory", 0)
    last_result = request.session.get("last_result", None)
    return render(request, "calculator/index.html", {
        "history": history,
        "memory": memory,
        "last_result": last_result,
    })


@require_POST
def calculate(request):
    operation = request.POST.get("operation", "").strip()
    a_raw = request.POST.get("a", "").strip()
    b_raw = request.POST.get("b", "").strip()

    last_result = request.session.get("last_result", None)

    def resolve(val):
        if val.lower() == "ans":
            if last_result is None:
                raise ValueError("No previous answer to use")
            return last_result
        return float(val)

    try:
        a = resolve(a_raw)
        b = resolve(b_raw) if b_raw and operation in BINARY_OPS else None
        result, expr = calc_engine(operation, a, b)

        if isinstance(result, float) and result.is_integer() and abs(result) < 1e15:
            result = int(result)
        elif isinstance(result, float):
            result = round(result, 10)

        history = request.session.get("history", [])
        history.insert(0, {"expr": expr, "result": result})
        if len(history) > HISTORY_LIMIT:
            history = history[:HISTORY_LIMIT]

        request.session["history"] = history
        request.session["last_result"] = result

        return JsonResponse({"ok": True, "result": result, "expr": expr})

    except (ValueError, ZeroDivisionError, OverflowError) as e:
        return JsonResponse({"ok": False, "error": str(e)})
    except Exception:
        return JsonResponse({"ok": False, "error": "Invalid input"})


@require_POST
def memory_action(request):
    action = request.POST.get("action", "")
    value_raw = request.POST.get("value", "0")
    memory = request.session.get("memory", 0)

    try:
        value = float(value_raw)
    except ValueError:
        value = 0

    if action == "store":
        memory = value
    elif action == "add":
        memory += value
    elif action == "clear":
        memory = 0

    request.session["memory"] = memory
    return JsonResponse({"ok": True, "memory": memory})


@require_POST
def clear_history(request):
    request.session["history"] = []
    return JsonResponse({"ok": True})
