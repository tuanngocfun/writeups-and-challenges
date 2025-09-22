#include <climits>
#include <iostream>

int main() {
    int x = INT_MAX;
    int y = x + 1;  // UB: signed overflow
    std::cout << y << "\n";
}

