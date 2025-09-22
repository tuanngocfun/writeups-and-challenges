#include <iostream>
#include <alloca.h>
#include <cstring>

int main() {
    size_t n = 16;
    char* buf = (char*)alloca(n);   // stack dynamic
    std::memset(buf, 0, n);
    buf[-1] = 'L';                  // Left alloca redzone (ca)
    buf[n]  = 'R';                  // Right alloca redzone (cb)
    std::cout << "x\n";
}

