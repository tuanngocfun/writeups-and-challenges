#include <cstdlib>
int main() {
    int* p = (int*)std::malloc(16);
    std::free(p);
    std::free(p);      // double free
    return 0;
}

