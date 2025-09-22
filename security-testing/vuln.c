#include <stdio.h>
#include <string.h>

void copy(char *src) {
    char buf[32];
    // lỗi: không kiểm soát độ dài
    strcpy(buf, src);
    printf("Copied: %s\n", buf);
}

int main() {
    char input[256];
    printf("Enter: ");
    gets(input);           // lỗi: gets() nguy hiểm (đã bị loại bỏ C11)
    copy(input);
    return 0;
}
