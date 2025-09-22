#include <stdio.h>
#include <string.h>

void copy(const char *src) {
    char buf[32];
    // dùng snprintf để giới hạn
    snprintf(buf, sizeof(buf), "%s", src);
    printf("Copied: %s\n", buf);
}

int main() {
    char input[256];
    printf("Enter: ");
    // dùng fgets thay gets
    if (fgets(input, sizeof(input), stdin) == NULL) return 1;
    // bỏ newline nếu có
    input[strcspn(input, "\n")] = '\0';
    copy(input);
    return 0;
}
