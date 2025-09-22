#include <iostream>
#include <cstdlib>

int main() {
    int* p = (int*)std::malloc(4 * sizeof(int));
    p[0] = 42;
    std::free(p);
    // Dangling deref:
    std::cout << p[0] << "\n";  // use-after-free
}

