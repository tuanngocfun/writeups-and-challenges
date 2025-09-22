// heap_oob_small.cpp
#include <cstdlib>
#include <iostream>
int main() {
    int* p = (int*)std::malloc(4 * sizeof(int)); // 16 bytes
    for (int i = 0; i < 4; ++i) p[i] = i;
    p[5] = 123;              // 8–12 bytes past end (lands in redzone)
    std::cout << p[5] << '\n';
    std::free(p);
}

