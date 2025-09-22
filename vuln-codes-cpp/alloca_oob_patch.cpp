#include <iostream>
#include <alloca.h>
#include <cstring>

int main() {
    size_t n = 16;
   char* raw = (char*)alloca(n + 2);   // thêm 2 byte canh
   char* buf = raw + 1;                // dịch vào giữa
   std::memset(buf, 0, n);
   raw[0]        = 'L';   // “trái” nhưng vẫn HỢP LỆ
   raw[n + 1]    = 'R';   // “phải” nhưng vẫn HỢP LỆ
}
