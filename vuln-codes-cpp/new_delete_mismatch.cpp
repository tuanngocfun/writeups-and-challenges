#include <iostream>
int main() {
    int* a = new int[4];
    for (int i=0;i<4;++i) a[i] = i;
    delete a;          // sai: phải là delete[]
    return 0;
}

