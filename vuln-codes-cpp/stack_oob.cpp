#include <iostream>

int main() {
    int a[4] = {0,1,2,3};
    a[4] = 99;   // OOB write on stack
    std::cout << a[4] << "\n";
}

