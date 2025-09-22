#include <cstdint>
#include <cstring>

int main() {
    char buf[16];                 // `char` already has alignment 1; alignas(1) is redundant
    int val = 0x12345678;
    std::memcpy(&buf[1], &val, sizeof(val));   // write bytes at an odd offset

    int out;                      // properly aligned object
    std::memcpy(&out, &buf[1], sizeof(out));   // safe read
    return out;
}

