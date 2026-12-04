#include <iostream> // Для ввода/вывода (std::cout)
// Тип long long используется, так как факториал растет очень быстро 
long long factorial(int n) {
    // Базовый случай (условие остановки рекурсии).
    // Факториал 0 и 1 равен 1.
    if (n <= 1) return 1;
    // Шаг рекурсии: n! = n * (n-1)!
    // Функция вызывает саму себя с аргументом на единицу меньше.
    return n * factorial(n - 1);
}
long long factorialIter(int n) {
    long long result = 1; // Начинаем с 1, так как умножение на 1 не меняет результат
    // Цикл от 1 до n включительно
    for (int i = 1; i <= n; ++i) {
        // На каждой итерации домножаем текущий результат на i
        result *= i; 
    }
    // Возвращаем итоговое значение
    return result;
}
int main() {
    std::cout << factorial(4) << "\n";
    std::cout << factorialIter(4) << "\n";
    return 0;
}
