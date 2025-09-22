#include <cstdlib>
int main() {
    int x = 42;
    std::free(&x);     // không phải vùng malloc/new
    return 0;
}

