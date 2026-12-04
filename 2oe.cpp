#include <iostream>
long long factorial(int n) {
    if (n<=1) return 1;
    return n * factorial(n-1);
}
long long factorialIter(int n){
    long long result=1;
    for (int i=1;i<= n;++i){
        result *=i;
    }
    return result;
}
int main() {
    std::cout << factorial(4) << "\n";
    std::cout << factorialIter(4) <<"\n";
    return 0;
}
