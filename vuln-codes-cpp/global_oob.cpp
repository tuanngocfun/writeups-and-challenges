#include <iostream>
int G[4] = {0,1,2,3};
int main() {
    G[4] = 99;                 // OOB trên biến global
    std::cout << G[4] << "\n";
}

