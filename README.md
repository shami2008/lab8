# Лабораторная работа №8
## Функции и модули

**Выполнила:** Губеева Альбина  
**Группа:** 861-243

---

## Цели работы

1. Познакомиться с понятием функции, рекурсии и модуля
2. Научиться объявлять и вызывать функции в Python и C++
3. Изучить передачу параметров, возврат значений, области видимости
4. Освоить рекурсивные алгоритмы, создание собственных модулей
5. Применить полученные знания для модульного программирования
6. Отработать навыки работы с Git: коммиты, ветвление, push

**Формируемые компетенции:** ППК-Р1.1, ППК-Р1.4, ППК-Р1.5

---

## План работы

- **Часть 1. Теория: Функции** — объявление и вызов, параметры и возврат значений, области видимости, перегрузка (C++), лямбда-выражения
- **Часть 2. Теория: Рекурсия** — базовый случай, примеры, сравнение с итерацией
- **Часть 3. Теория: Модули** — создание собственных модулей в Python и C++, обработка исключений
- **Часть 4. Практика** — задания на закрепление, работа в мини-группах, сдача отчёта и защита

---

## Структура проекта
lab8/
├── main.py # Точка входа Python
├── functions.py # Пользовательский модуль Python
├── main.cpp # Точка входа C++
├── functions.hpp # Заголовочный файл (объявления)
├── functions.cpp # Реализация функций C++
└── README.md

---

##Python (1oe.py)
#loe
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

for num in range(1, 20):
    if is_prime(num):
        print(num, end=" ")
       вывод: 2 3 5 7 11 13 17 19
       ### C++ (`1oe.cpp`)

```cpp
#include <iostream>
#include <cmath>

bool isPrime(int n) {
    if (n < 2) return false;
    for (int i = 2; i <= std::sqrt(n); ++i) {
        if (n % i == 0) return false;
    }
    return true;
}

int main() {
    for (int num = 1; num < 20; ++num) {
        if (isPrime(num)) {
            std::cout << num << " ";
        }
    }
    std::cout << "\n";
    return 0;
}
```

---

## Задание 2. Факториал через рекурсию

### Python (`2oe.py`)

```python
#2oe
def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def factorial_iter(n: int) -> int:
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(5))
print(factorial_iter(5))
```

**Вывод:** `120` / `120`

### C++ (`2oe.cpp`)

```cpp
#include <iostream>

long long factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}

long long factorialIter(int n) {
    long long result = 1;
    for (int i = 1; i <= n; ++i) {
        result *= i;
    }
    return result;
}

int main() {
    std::cout << factorial(4) << "\n";
    std::cout << factorialIter(4) << "\n";
    return 0;
}
```

**Вывод:** `24` / `24`

---

## Задание 3. Модуль `math_utils` (НОД, НОК, совершенное число)

### Python — `math_utils.py`

```python
def gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a: int, b: int) -> int:
    return abs(a * b) // gcd(a, b)

def is_perfect(n: int) -> bool:
    if n < 2:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum == n
```

### Python — `main.py`

```python
from math_utils import gcd, lcm, is_perfect

print(gcd(48, 18))
print(lcm(4, 6))
print(is_perfect(28))
```

**Вывод:** `6` / `12` / `True`

### C++ — `math_utils.h`

```cpp
#include <iostream>
#ifndef MATH_UTILS_H
#define MATH_UTILS_H

int gcb(int a, int b);
int lcm(int a, int b);
bool isPerfect(int n);

#endif
```

### C++ — `math_utils.cpp`

```cpp
#include "math_utils.h"

int gcb(int a, int b) {
    while (b != 0) {
        int temp = b;
        b = a % b;
        a = temp;
    }
    return a;
}

int lcm(int a, int b) {
    return (a * b) / gcb(a, b);
}

bool isPerfect(int n) {
    if (n < 2) return false;
    int sum = 0;
    for (int i = 1; i < n; i++) {
        if (n % i == 0) sum += i;
    }
    return sum == n;
}
```

### C++ — `main.cpp`

```cpp
#include <iostream>
#include "math_utils.h"

int main() {
    std::cout << gcb(48, 18) << std::endl;
    std::cout << lcm(4, 6) << std::endl;
    std::cout << isPerfect(28) << std::endl;
    return 0;
}
```

**Вывод:** `6` / `12` / `1`

---

## Задание 4. Рекурсивные алгоритмы

### Python (`4oe.py`)

```python
def sum_digits(n: int) -> int:
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)

def reverse_string(s: str) -> str:
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]

def is_palindrome(s: str) -> bool:
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])

def binary_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)
    else:
        return binary_search(arr, target, low, mid - 1)

print(sum_digits(123456))
print(reverse_string("Python"))
print(is_palindrome("racecar"))
print(binary_search([1, 2, 3, 4, 5], 3))
```

**Вывод:** `21` / `nohtyP` / `True` / `2`

### C++ (`4oe.cpp`)

```cpp
#include <iostream>
#include <string>

int sumDigits(int n) {
    if (n < 10) return n;
    return n % 10 + sumDigits(n / 10);
}

std::string reverseString(const std::string& s) {
    if (s.length() <= 1) return s;
    return reverseString(s.substr(1)) + s[0];
}

bool isPalindrome(const std::string& s) {
    if (s.length() <= 1) return true;
    if (s[0] != s.back()) return false;
    return isPalindrome(s.substr(1, s.length() - 2));
}

int binarySearch(int arr[], int target, int low, int high) {
    if (low > high) return -1;
    int mid = (low + high) / 2;
    if (arr[mid] == target) return mid;
    if (arr[mid] < target) return binarySearch(arr, target, mid + 1, high);
    return binarySearch(arr, target, low, mid - 1);
}

int main() {
    std::cout << sumDigits(123456) << "\n";
    std::cout << reverseString("Python") << "\n";
    std::cout << isPalindrome("racecar") << "\n";
    int arr[] = {1, 2, 3, 4, 5};
    std::cout << binarySearch(arr, 3, 0, 4) << "\n";
    return 0;
}
```
---

## Задание 5. Вариант 1. Модуль для работы со строками

### C++ — `STRING_UTILS.h`

```cpp
#include STRING_UTILS_H
#define STRING_UTILS_H

#include <string>

bool isPalindrome(std::string s);
bool isAnagram(std::string s1, std::string s2);
int countWords(std::string s);

#endif
```
### C++ — `STRING_UTILS.cpp`

```cpp
#include <iostream>
#include "STRING_UTILS.h"
#include <algorithm>
#include <cctype>
#include <string>
#include <locale.h>

bool isPalindrome(std::string s) {
    std::string clean = "";
    for (char c : s) {
        // ИСПРАВЛЕНО: приводим к unsigned char для безопасности с кириллицей
        if (std::isalnum(static_cast<unsigned char>(c))) {
            clean += std::tolower(static_cast<unsigned char>(c));
        }
    }
    std::string rev = clean;
    std::reverse(rev.begin(), rev.end());
    return clean == rev;
}

bool isAnagram(std::string s1, std::string s2) {
    // Если длины разные - это точно не анаграммы
    if (s1.length() != s2.length()) return false;

    // Сортируем обе строки и сравниваем
    std::sort(s1.begin(), s1.end());
    std::sort(s2.begin(), s2.end());
    return s1 == s2;
}

int countWords(std::string s) {
    int count = 0;
    bool inWord = false;
    for (char c : s) {
        if (std::isspace(static_cast<unsigned char>(c))) {
            inWord = false; // Пробел - конец слова
        } else if (!inWord) {
            inWord = true; // Начало нового слова
            count++;
        }
    }
    return count;
}

int main() {
    setlocale(LC_ALL, "Russian");
    std::cout << "--- Тести ---\n";
    std::cout << "Напидром 'Hello': "
              << (isPalindrome("hello") ? "Да" : "Нет") << "\n";
    std::cout << "Напидром 'A man, a plan, a canal: Panama': "
              << (isPalindrome("A man, a plan, a canal: Panama") ? "Да" : "Нет") << "\n";
    std::cout << "Анаграмма 'listen' и 'silent': "
              << (isAnagram("listen", "silent") ? "Да" : "Нет") << "\n";
    std::cout << "Анаграмма 'hello' и 'world': "
              << (isAnagram("hello", "world") ? "Да" : "Нет") << "\n";
    std::cout << "Слов в 'Hello world from C++': "
              << countWords("Hello world from C++") << "\n";
    std::cout << "Слов в ' ' (только пробелы): "
              << countWords(" ") << "\n";
    return 0;
}
```

### Python — модуль строк

```python
import re
from collections import Counter

# Приводит строку к «нормальному» виду для сравнений
# (приводит к нижнему регистру, оставляет только буквы и цифры)
def normalize(text: str) -> str:
    return re.sub(r"[^a-zа-яё0-9]", "", text.lower())

# Проверяет, является ли строка палиндромом
def is_palindrome(text: str) -> bool:
    cleaned = normalize(text)
    return cleaned == cleaned[::-1]

# Проверяет, являются ли две строки анаграммами
def is_anagram(a: str, b: str) -> bool:
    # Если после нормализации строки разной длины,
    # они точно не могут быть анаграммами
    a_norm, b_norm = normalize(a), normalize(b)
    if len(a_norm) != len(b_norm):
        return False

    # Сравниваем частотные словари символов
    return Counter(a_norm) == Counter(b_norm)

# Считает количество слов в строке
def count_words(text: str) -> int:
    # \w+ — одна или более букв/цифр/подчёркиваний подряд,
    # re.UNICODE (по умолчанию в Python 3) учитывает кириллицу.
    return len(re.findall(r"\w+", text))

# ---------- Демонстрация работы модуля ----------
if __name__ == "__main__":
    print("Палиндром:")
    print(" 'А роза упала на лапу Азора' ->",
          is_palindrome("А роза упала на лапу Азора"))
    print(" 'racecar' ->", is_palindrome("racecar"))
    print(" 'hello' ->", is_palindrome("hello"))

    print("\nАнаграмма:")
    print(" 'Listen' / 'Silent' ->", is_anagram("Listen", "Silent"))
    print(" 'Кот' / 'Ток' ->", is_anagram("Кот", "Ток"))
    print(" 'hello' / 'world' ->", is_anagram("hello", "world"))

    print("\nПодсчёт слов:")
    print(" 'Hello, world!' ->", count_words("Hello, world!"))
    print(" ' Привет мир ' ->", count_words(" Привет мир "))
    print(" '' ->", count_words(""))
```

**Вывод (Python):**
```
Палиндром:
 'А роза упала на лапу Азора' -> True
 'racecar' -> True
 'hello' -> False

Анаграмма:
 'Listen' / 'Silent' -> True
 'Кот' / 'Ток' -> True
 'hello' / 'world' -> False

Подсчёт слов:
 'Hello, world!' -> 2
 ' Привет мир ' -> 2
 '' -> 0
```

---

## Задание 6. Модуль `geometry` (площади круга, прямоугольника, треугольника)

### C++ — `geometry.h`

```cpp
#ifndef GEOMETRY_H
#define GEOMETRY_H

double areaCircle(double radius, double pi = 3.14159);
double areaRectangle(double width, double height);
double areaTriangle(double a, double b, double c);

#endif
```

### C++ — `geometry.cpp`

```cpp
#include <iostream>
#include <iomanip>
#include <cmath>
#include <stdexcept>
#include <locale.h>
#include "geometry.h"

double areaCircle(double radius, double pi) {
    if (radius < 0) {
        throw std::invalid_argument("Радиус не может быть отрицательным");
    }
    return pi * radius * radius;
}

double areaRectangle(double width, double height) {
    if (width < 0 || height < 0) {
        throw std::invalid_argument("Стороны не могут быть отрицательными");
    }
    return width * height;
}

double areaTriangle(double a, double b, double c) {
    if (a < 0 || b < 0 || c < 0) {
        throw std::invalid_argument("Стороны не могут быть отрицательными");
    }
    if (a + b <= c || a + c <= b || b + c <= a) {
        throw std::invalid_argument("Треугольник с такими сторонами не существует");
    }
    double p = (a + b + c) / 2.0;
    return std::sqrt(p * (p - a) * (p - b) * (p - c));
}

int main() {
    setlocale(LC_ALL, "Russian");
    std::cout << std::fixed << std::setprecision(4);
    std::cout << "--- Тестирование модуля Geometry ---\n\n";
    std::cout << "Круг (радиус 5, pi по умолчанию 3.14159):\n";
    std::cout << "Площадь = " << areaCircle(5.0) << "\n";
    std::cout << "Круг (радиус 5, точное pi 3.14159265):\n";
    std::cout << "Площадь = " << areaCircle(5.0, 3.14159265) << "\n\n";
    std::cout << "Прямоугольник (10 x 5):\n";
    std::cout << "Площадь = " << areaRectangle(10.0, 5.0) << "\n\n";
    std::cout << "Треугольник (стороны 3, 4, 5):\n";
    std::cout << "Площадь = " << areaTriangle(3.0, 4.0, 5.0) << "\n\n";
    std::cout << "--- Проверка ошибок ---\n";
    try {
        std::cout << "Попытка создать треугольник со сторонами 1, 1, 10...\n";
        areaTriangle(1.0, 1.0, 10.0);
    } catch (const std::exception& e) {
        std::cout << "Ошибка: " << e.what() << "\n";
    }
    try {
        std::cout << "Попытка вычислить круг с радиусом -5...\n";
        areaCircle(-5.0);
    } catch (const std::exception& e) {
        std::cout << "Ошибка: " << e.what() << "\n";
    }
    return 0;
}
```

**Вывод:**
```
--- Тестирование модуля Geometry ---

Круг (радиус 5, pi по умолчанию 3.14159):
Площадь = 78.5397
Круг (радиус 5, точное pi 3.14159265):
Площадь = 78.5398
Прямоугольник (10 x 5):
Площадь = 50.0000
Треугольник (стороны 3, 4, 5):
Площадь = 6.0000

--- Проверка ошибок ---
Попытка создать треугольник со сторонами 1, 1, 10...
Ошибка: Треугольник с такими сторонами не существует
Попытка вычислить круг с радиусом -5...
Ошибка: Радиус не может быть отрицательным
```

---

## Задание 7. Рекурсивное возведение в степень и сравнение производительности (Python)

```python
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
    print(f"Рекурсивная версия: {time_rec:.2f} мс")

    time_iter = measure_time(power_iterative, base, exp, iterations)
    print(f"Итеративная версия: {time_iter:.2f} мс")

    time_math = measure_time(math.pow, base, exp, iterations)
    print(f"Встроенная math.pow: {time_math:.2f} мс")

    time_op = measure_time(lambda b, e: b ** e, base, exp, iterations)
    print(f"Оператор **: {time_op:.2f} мс\n")

    print("--- Проверка результатов ---")
    print(f"Рекурсивная: {power_recursive(base, exp)}")
    print(f"Итеративная: {power_iterative(base, exp)}")
    print(f"math.pow: {math.pow(base, exp)}")
    print(f"Оператор **: {base ** exp}")
```

**Вывод:**
```
--- Сравнение производительности возведения в степень (Python) ---
База: 1.0001, Степень: 1000
Итераций для замера: 100000

Рекурсивная версия: 199.06 мс
Итеративная версия: 2916.21 мс
Встроенная math.pow: 10.38 мс
Оператор **: 8.57 мс

--- Проверка результатов ---
Рекурсивная: 1.1051653926032
Итеративная: 1.1051653926032188
math.pow: 1.1051653926032206
Оператор **: 1.1051653926032206
```

---

## Задание 8. Меню и вынесение функций в отдельные файлы (C++)

```cpp
#include <iostream>
#include <string>
#include <limits>
#include <locale.h>
#include "math_utils.h"
#include "math_advanced.h"
#include "recursion_utils.h"
#include "string_utils.h"

void clearInput() {
    std::cin.clear();
    std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
}

int main() {
    setlocale(LC_ALL, "Russian");
    int choice;

    while (true) {
        std::cout << "in=== ГЛАВНОЕ МЕНЮ ===\n";
        std::cout << "1. Базовые математические функции (Простое, Факториал, Степень)\n";
        std::cout << "2. Продвинутая математика (НОД, НОК, Совершенное число)\n";
        std::cout << "3. Рекурсивные алгоритмы (Сумма цифр, Реверс, Палиндром, Поиск)\n";
        std::cout << "4. Работа со строками (Палиндром, Анаграмма, Слова)\n";
        std::cout << "0. Выход\n";
        std::cout << "Выбор: ";

        if (!(std::cin >> choice)) { clearInput(); continue; }
        clearInput();

        if (choice == 0) break;

        switch (choice) {
            case 1: {
                int sub;
                std::cout << "in1.Проверка простоты 2.Факториал(рек) 3.Факториал(итер) "
                             "4.Степень(рек) 5.Степень(итер)\nВыбор: ";
                std::cin >> sub; clearInput();
                if (sub == 1) {
                    int n; std::cout << "Число: "; std::cin >> n;
                    std::cout << (isPrime(n) ? "Простое" : "Не простое") << "\n";
                } else if (sub == 2 || sub == 3) {
                    int n; std::cout << "Число: "; std::cin >> n;
                    std::cout << "Результат: "
                              << (sub == 2 ? factorial(n) : factorialiter(n)) << "\n";
                } else if (sub == 4 || sub == 5) {
                    double b; int e;
                    std::cout << "База и степень: "; std::cin >> b >> e;
                    std::cout << "Результат: "
                              << (sub == 4 ? power_recursive(b, e) : power_iterative(b, e))
                              << "\n";
                }
                break;
            }
            case 2: {
                int sub, a, b;
                std::cout << "\n1.НОД 2.НОК 3.Совершенное число\nВыбор: ";
                std::cin >> sub; clearInput();
                if (sub == 1 || sub == 2) {
                    std::cout << "Два числа: "; std::cin >> a >> b;
                    std::cout << "Результат: "
                              << (sub == 1 ? gcd(a, b) : lcm(a, b)) << "\n";
                } else if (sub == 3) {
                    std::cout << "Число: "; std::cin >> a;
                    std::cout << (isPerfect(a) ? "Совершенное" : "Не совершенное") << "\n";
                }
                break;
            }
            case 3: {
                int sub;
                std::cout << "\n1.Сумма цифр 2.Реверс строки 3.Палиндром(рек) "
                             "4.Бинарный поиск\nВыбор: ";
                std::cin >> sub; clearInput();
                if (sub == 1) {
                    int n; std::cout << "Число: "; std::cin >> n;
                    std::cout << "Сумма: " << sumDigits(n) << "\n";
                } else if (sub == 2 || sub == 3) {
                    std::string s; std::cout << "Строка: "; std::getline(std::cin, s);
                    if (sub == 2) std::cout << "Реверс: " << reverseString(s) << "\n";
                    else std::cout << (isPalindromeRec(s) ? "Да" : "Нет") << "\n";
                } else if (sub == 4) {
                    int arr[] = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
                    int target; std::cout << "Искать число (1-10): "; std::cin >> target;
                    int res = binarySearch(arr, target, 0, 9);
                    if (res != -1) std::cout << "Найдено на индексе " << res << "\n";
                    else std::cout << "Не найдено\n";
                }
                break;
            }
            case 4: {
                int sub;
                std::cout << "\n1.Палиндром 2.Анаграмма 3.Подсчет слов\nВыбор: ";
                std::cin >> sub; clearInput();
                if (sub == 1 || sub == 3) {
                    std::string s; std::cout << "Строка: "; std::getline(std::cin, s);
                    if (sub == 1) std::cout << (isPalindrome(s) ? "Да" : "Нет") << "\n";
                    else std::cout << "Слов: " << countWords(s) << "\n";
                } else if (sub == 2) {
                    std::string s1, s2;
                    std::cout << "Строка 1: "; std::getline(std::cin, s1);
                    std::cout << "Строка 2: "; std::getline(std::cin, s2);
                    // продолжение обрезано в отчёте
                }
                break;
            }
        }
    }
    return 0;
}

---


    
