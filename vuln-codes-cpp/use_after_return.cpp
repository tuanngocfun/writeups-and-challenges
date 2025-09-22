#include <iostream>

__attribute__((noinline))
int* bad() {
    int local = 123;
    return &local;  // returns pointer to dead stack frame
}

int main() {
    int* p = bad();
    std::cout << *p << "\n"; // use-after-return
}
