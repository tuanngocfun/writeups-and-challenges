#include <iostream>
int main() {
    int* a = new int[4];
    for (int i=0;i<4;++i) a[i]=i;
    a[4] = 123;               // OOB: đè cookie của new[]
    std::cout << a[4] << "\n";
    delete[] a;
}

