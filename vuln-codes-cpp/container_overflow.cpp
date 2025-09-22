#include <iostream>
struct Box { int a[4]; int guard; };

int main() {
    Box b{}; b.guard = 777;
    for (int i=0;i<4;++i) b.a[i] = i;
    b.a[5] = 123;          // OOB trong cùng object -> ghi tràn sang guard
    std::cout << b.guard << "\n";
}

