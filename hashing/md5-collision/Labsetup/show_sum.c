
#include <stdio.h>
#include <string.h>
#include <stdint.h>

#ifndef HERO_SIZE
#define HERO_SIZE 512
#endif

// Fill .data with non-zero so it goes to .data (not .bss)
unsigned char hero[HERO_SIZE] = { [0 ... HERO_SIZE-1] = 0x41 }; // 'A' = 0x41

int main(void) {
    // Behavior depends on the first 128 bytes of hero
    int sum = 0;
    for (int i = 0; i < 128; ++i) sum += hero[i];
    printf("SUM=%d\n", sum);
    if ((sum % 2) == 0) puts("BENIGN");
    else                puts("MALICIOUS");
    return 0;
}
