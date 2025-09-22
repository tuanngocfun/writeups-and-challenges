#include <cstdlib>
int main() {
    char* p = (char*)std::malloc(4);
    p[100] = 1;          // way past end
    return 0;
}
