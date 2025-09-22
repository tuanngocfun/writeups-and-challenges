#include <iostream>

__attribute__((noinline)) int idx(int n) { return n; }

volatile int sink; // prevent dead-store elimination

int main() {
    int a[4] = {0,1,2,3};
    int i = idx(4);      // not a compile-time constant anymore
    a[i] = 99;           // OOB write
    sink = a[i];         // OOB read
    std::cout << sink << "\n";
}
