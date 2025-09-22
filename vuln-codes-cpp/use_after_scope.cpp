#include <iostream>
__attribute__((noinline)) void sink(int* q) { std::cout << *q << "\n"; }

int main() {
    int* p;
    {
        int x = 5;   // sẽ được đặt trên stack
        p = &x;      // thoát ra khỏi scope
    }
    sink(p);         // deref xảy ra ở hàm khác, sau khi scope kết thúc
}

