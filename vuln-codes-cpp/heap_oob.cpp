#include <iostream>
#include <cstdlib>

int main() {
    int* p = (int*)std::malloc(4 * sizeof(int));
    for (int i = 0; i < 4; ++i) p[i] = i;
    // OOB write:
    p[4] = 123;  // <-- one past the end
    std::cout << p[4] << "\n";
    std::free(p);
}

