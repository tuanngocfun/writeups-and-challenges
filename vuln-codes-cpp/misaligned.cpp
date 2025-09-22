#include <cstdint>
#include <cstring>

int main() {
    alignas(1) char buf[16];
    // Put an int starting at buf[1] -> misaligned on many archs
    int val = 0x12345678;
    std::memcpy(&buf[1], &val, sizeof(val));
    int* p = reinterpret_cast<int*>(&buf[1]); // misaligned
    return *p;  // UB: misaligned deref
}

