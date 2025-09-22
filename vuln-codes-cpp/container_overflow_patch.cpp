#include <iostream>
struct Box { int a[4]; int guard; };
int main() {
    Box b{};
    std::cout << "addr(&b)      = " << (void*)&b << "\n";
    std::cout << "addr(&b.a[0]) = " << (void*)&b.a[0] << "\n";
    for (int i=0;i<6;++i)
        std::cout << "addr(&b.a["<<i<<"]) = " << (void*)(&b.a[i]) << "\n";
    std::cout << "addr(&b.guard)= " << (void*)&b.guard << "\n";
}

