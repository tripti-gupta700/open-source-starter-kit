#include <iostream>
using namespace std;

// Fibonacci function with input validation
int fibonacci(int n) {
    if (n < 0) {
        cout << "Invalid input" << endl;
        return -1;
    }
    if (n == 0) return 0;
    if (n == 1) return 1;

    int a = 0, b = 1, result;
    for (int i = 2; i <= n; i++) {
        result = a + b;
        a = b;
        b = result;
    }
    return result;
}

int main() {
    // Test cases
    cout << "fib(0) = " << fibonacci(0) << endl;   // Expected: 0
    cout << "fib(1) = " << fibonacci(1) << endl;   // Expected: 1
    cout << "fib(5) = " << fibonacci(5) << endl;   // Expected: 5
    cout << "fib(10) = " << fibonacci(10) << endl; // Expected: 55
    fibonacci(-1); // Expected: Invalid input

    return 0;
}