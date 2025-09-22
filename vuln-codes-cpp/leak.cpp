#include <cstdlib>

int main() {
    int* p = (int*)std::malloc(100 * sizeof(int));
    p[0] = 1;
    // Forgot free -> leak
    return 0;
}

