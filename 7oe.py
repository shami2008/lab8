import time      # Для замера времени выполнения (perf_counter)
import math      # Для встроенной функции math.pow
import sys       # Для изменения лимита рекурсии

# По умолчанию в Python лимит рекурсии 1000 вызовов.
# Увеличиваем до 2000, чтобы наша рекурсивная функция не упала с ошибкой RecursionError
sys.setrecursionlimit(2000)

# ==========================================
# 1. РЕКУРСИВНАЯ ФУНКЦИЯ
# ==========================================
def power_recursive(base, exp):
    # Базовый случай: любое число в степени 0 равно 1
    if exp == 0:
        return 1.0
    
    # Обработка отрицательной степени (a^-n = 1 / a^n)
    if exp < 0:
        return 1.0 / power_recursive(base, -exp)
    
    # Оптимизация (быстрое возведение в степень):
    # Если степень четная, возводим в квадрат половину степени
    if exp % 2 == 0:
        half = power_recursive(base, exp // 2)
        return half * half
    # Если нечетная, отнимаем единицу и умножаем на базу
    else:
        return base * power_recursive(base, exp - 1)

# ==========================================
# 2. ИТЕРАТИВНАЯ ФУНКЦИЯ (через цикл)
# ==========================================
def power_iterative(base, exp):
    # Обработка отрицательной степени
    if exp < 0:
        base = 1.0 / base
        exp = -exp
    
    result = 1.0
    # Простой цикл: умножаем result на base ровно exp раз
    for _ in range(exp):
        result *= base
    return result

# ==========================================
# 3. ФУНКЦИЯ ЗАМЕРА ВРЕМЕНИ 
# ==========================================
def measure_time(func, base, exp, iterations):
    # time.perf_counter() - самый точный таймер в Python
    start = time.perf_counter()
    # Запускаем функцию в цикле (iterations раз), чтобы замерять не микросекунды, а миллисекунды
    for _ in range(iterations):
        result = func(base, exp)   
    end = time.perf_counter()
    # Возвращаем время в миллисекундах (умножаем секунды на 1000)
    return (end - start) * 1000
if __name__ == "__main__":
    # Берем базу близкую к 1, чтобы результат не был бесконечностью при степени 1000
    base = 1.0001
    exp = 1000
    iterations = 100000  # Количество повторов для точного замера (100 тысяч)
    print("--- Сравнение производительности возведения в степень (Python) ---")
    print(f"База: {base}, Степень: {exp}")
    print(f"Итераций для замера: {iterations}\n")
    # Замер рекурсивной версии
    time_rec = measure_time(power_recursive, base, exp, iterations)
    print(f"Рекурсивная версия:  {time_rec:.2f} мс")
    # Замер итеративной версии
    time_iter = measure_time(power_iterative, base, exp, iterations)
    print(f"Итеративная версия:  {time_iter:.2f} мс")
    # Замер встроенной функции math.pow (написана на C)
    time_math = measure_time(math.pow, base, exp, iterations)
    print(f"Встроенная math.pow: {time_math:.2f} мс")
    # Замер оператора **
    time_op = measure_time(lambda b, e: b ** e, base, exp, iterations)
    print(f"Оператор **:         {time_op:.2f} мс\n")
    # Проверка результатов: все функции должны выдать примерно одинаковое число
    print("--- Проверка результатов ---")
    print(f"Рекурсивная: {power_recursive(base, exp)}")
    print(f"Итеративная: {power_iterative(base, exp)}")
    print(f"math.pow:    {math.pow(base, exp)}")
    print(f"Оператор **: {base ** exp}")   
