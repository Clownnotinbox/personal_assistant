from asteval import Interpreter

def calculator():
    aeval = Interpreter()
    print("\n--- Калькулятор ---")
    print("Введите арифметическое выражение или 'выход' для завершения.")
    while True:
        expr = input(">> ")
        if expr.lower() in ['выход', 'exit', 'quit']:
            print("Выход из калькулятора.")
            break
        try:
            # Безопасный способ вычисления с использованием asteval
            result = aeval(expr)
            print(f"Результат: {result}")
        except ZeroDivisionError:
            print("Ошибка: Деление на ноль.")
        except Exception as e:
            print(f"Ошибка: Некорректное выражение. {e}")
