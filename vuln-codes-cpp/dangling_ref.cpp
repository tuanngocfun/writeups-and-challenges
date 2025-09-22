#include <iostream>
const int& bad() {
    static int* p;
    { int x = 7; p = &x; }   // x out-of-scope
    return *p;               // trả về ref tới vùng chết
}
int main() {
    int v = bad();           // UAS theo kiểu reference
    std::cout << v << "\n";
}

