#include <cstdint>

int main() {
    uint32_t x = 1;
    uint32_t y = 40;
    return (int)(x << y); // shift by >= width is UB
}

