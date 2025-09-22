#include <iostream>
#include <limits>

int main() {
    double huge = 1e400; // Inf in IEEE
    float f = huge;      // overflow converting double->float (Inf)
    std::cout << f << "\n";
}

