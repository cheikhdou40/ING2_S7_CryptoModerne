#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define KEYSIZE 16

void main() {
    char key[KEYSIZE];
    printf("%lld\n", (long long)time(NULL));
    srand(time(NULL));
    for (int i = 0; i < KEYSIZE; i++) {
        key[i] = rand() % 256;
        printf("%02x", (unsigned char)key[i]);
    }
    printf("\n");
}
