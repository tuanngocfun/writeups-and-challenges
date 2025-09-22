#include <iostream>
struct S { char a[8]; int x; };

int main(){
    S s{}; s.x = 1234;
    for (int i=0;i<16;++i) s.a[i] = 'Z'; // tràn từ a sang x
    std::cout << s.x << "\n";
}

