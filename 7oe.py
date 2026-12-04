import time
import math
import sys
sys.setrecursionlimit(2000)
def power_recursive(base, exp):
    if exp == 0:
        return 1.0
    if exp < 0:
        return 1.0 / power_recursive(base, -exp)
    if exp % 2 == 0:
        half = power_recursive(base, exp // 2)
        return half * half
    else:
        return base * power_recursive(base, exp - 1)
def power_iterative(base, exp):
    if exp < 0:
        base = 1.0 / base
        exp = -exp
    
    result = 1.0
    for _ in range(exp):
        result *= base
    return result
def measure_time(func, base, exp, iterations):
    start = time.perf_counter()
    for _ in range(iterations):
        result = func(base, exp)   
    end = time.perf_counter()
    return (end - start) * 1000
if __name__ == "__main__":
    base = 1.0001
    exp = 1000
    iterations = 100000 

    print("--- Сравнение производительности возведения в степень (Python) ---")
    print(f"База: {base}, Степень: {exp}")
    print(f"Итераций для замера: {iterations}\n")
    time_rec = measure_time(power_recursive, base, exp, iterations)
    print(f"Рекурсивная версия:  {time_rec:.2f} мс")
    time_iter = measure_time(power_iterative, base, exp, iterations)
    print(f"Итеративная версия:  {time_iter:.2f} мс")
    time_math = measure_time(math.pow, base, exp, iterations)
    print(f"Встроенная math.pow: {time_math:.2f} мс")
    time_op = measure_time(lambda b, e: b ** e, base, exp, iterations)
    print(f"Оператор **:         {time_op:.2f} мс\n")
    print("--- Проверка результатов ---")
    print(f"Рекурсивная: {power_recursive(base, exp)}")
    print(f"Итеративная: {power_iterative(base, exp)}")
    print(f"math.pow:    {math.pow(base, exp)}")
    print(f"Оператор **: {base ** exp}")    
    
