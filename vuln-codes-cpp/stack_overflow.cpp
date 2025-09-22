#include <iostream>
__attribute__((noinline)) void boom(int d) { boom(d+1); }
int main(){ boom(0); }

