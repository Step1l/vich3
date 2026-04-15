import math
import sys

# Импорт функций интегрирования (предполагается, что файлы лежат рядом)
try:
    from leftrec import leftrec
    from midlerec import midlerec
    from rightrec import rightrec
    from trapezoid import trapezoid
    from simpson import simpson
    from runge import runge
except ImportError as e:
    print(f"Ошибка импорта модулей: {e}")
    print("Убедитесь, что все файлы методов (leftrec.py, midlerec.py, ...) находятся рядом с main.py")
    sys.exit(1)


# ==================================================
# Набор из 5 функций на выбор пользователя
# ==================================================
FUNCTIONS = {
    1: ("f(x) = sin(x)", lambda x: math.sin(x)),
    2: ("f(x) = cos(x)", lambda x: math.cos(x)),
    3: ("f(x) = x^2", lambda x: x ** 2),
    4: ("f(x) = e^x", lambda x: math.exp(x)),
    5: ("f(x) = 1 / (1 + x^2)", lambda x: 1 / (1 + x ** 2)),
}


# ==================================================
# Вспомогательные функции безопасного ввода
# ==================================================
def input_float(prompt):
    """
    Запрашивает вещественное число.
    Поддерживает как точку, так и запятую в качестве десятичного разделителя.
    """
    while True:
        s = input(prompt).strip()
        # Заменяем запятую на точку, чтобы float() понял число
        s = s.replace(',', '.')
        try:
            return float(s)
        except ValueError:
            print("Ошибка: введите число (например, 3.14 или 5,2).")


def input_positive_float(prompt):
    """Запрашивает положительное вещественное число."""
    while True:
        value = input_float(prompt)
        if value > 0:
            return value
        print("Ошибка: число должно быть положительным (> 0).")


def input_interval():
    """Запрашивает a и b, гарантирует a < b."""
    while True:
        a = input_float("Введите нижний предел интегрирования a: ")
        b = input_float("Введите верхний предел интегрирования b: ")
        if a == b:
            print("Ошибка: a и b не должны совпадать (интеграл равен 0).")
        else:
            if a > b:
                print(f"Предупреждение: a > b. Границы переставлены: a={b}, b={a}")
                a, b = b, a
            return a, b


def choose_function():
    """Выводит меню функций и возвращает выбранную функцию (callable)."""
    print("\nДоступные подынтегральные функции:")
    for key, (desc, _) in FUNCTIONS.items():
        print(f"  {key}. {desc}")
    print("  0. Выход из программы")

    while True:
        try:
            choice = int(input("\nВыберите номер функции (0-5): "))
            if choice == 0:
                print("Работа программы завершена.")
                sys.exit(0)
            if choice in FUNCTIONS:
                desc, func = FUNCTIONS[choice]
                print(f"Выбрана: {desc}")
                return func
            else:
                print("Ошибка: введите число от 0 до 5.")
        except ValueError:
            print("Ошибка: введите целое число.")


def choose_method():
    """Выводит меню методов и возвращает (функция_метода, k)."""
    methods = {
        1: ("Метод левых прямоугольников", leftrec, 2),
        2: ("Метод средних прямоугольников", midlerec, 2),
        3: ("Метод правых прямоугольников", rightrec, 2),
        4: ("Метод трапеций", trapezoid, 2),
        5: ("Метод Симпсона", simpson, 4),
    }

    print("\nДоступные методы интегрирования:")
    for key, (name, _, _) in methods.items():
        print(f"  {key}. {name}")
    print("  0. Выход из программы")

    while True:
        try:
            choice = int(input("\nВыберите номер метода (0-5): "))
            if choice == 0:
                print("Работа программы завершена.")
                sys.exit(0)
            if choice in methods:
                name, method_func, k = methods[choice]
                print(f"Выбран: {name}")
                return method_func, k
            else:
                print("Ошибка: введите число от 0 до 5.")
        except ValueError:
            print("Ошибка: введите целое число.")


# ==================================================
# Основной цикл приложения
# ==================================================
def main():
    print("=" * 50)
    print("Программа вычисления определённого интеграла")
    print("с автоматическим подбором шага (правило Рунге)")
    print("=" * 50)

    # 1. Выбор функции
    f = choose_function()

    # 2. Выбор метода интегрирования
    method_func, k = choose_method()

    # 3. Ввод границ
    a, b = input_interval()

    # 4. Ввод точности
    eps = input_positive_float("Введите требуемую точность eps (например, 0.001): ")

    print("\nВыполняется вычисление интеграла...")
    try:
        result, n = runge(method_func, f, a, b, eps, k)
        print("\n" + "-" * 40)
        print(f"Результат интегрирования: I = {result:.12f}")
        print(f"Заданная точность eps = {eps}")
        print(f"Конечное число разбиений n = {n}")
        print("-" * 40)
    except Exception as e:
        print(f"\nОшибка при вычислении: {e}")
        print("Возможно, метод не сошёлся за допустимое число итераций.")
        print("Попробуйте увеличить точность или выбрать другой метод.")

    # 5. Предложение повторить
    again = input("\nХотите вычислить ещё один интеграл? (да/нет): ").strip().lower()
    if again in ("да", "д", "yes", "y"):
        main()
    else:
        print("Программа завершена.")


if __name__ == "__main__":
    main()