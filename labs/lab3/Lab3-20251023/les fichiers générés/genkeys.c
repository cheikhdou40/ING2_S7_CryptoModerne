#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define KEYSIZE 16

int main(int argc, char **argv)
{
    if (argc != 3) {
        printf("Usage: %s start_time end_time\n", argv[0]);
        return 1;
    }

    long start = atol(argv[1]);
    long end   = atol(argv[2]);

    for (long t = start; t <= end; t++) {
        unsigned char key[KEYSIZE];

        srand((unsigned int)t);
        for (int i = 0; i < KEYSIZE; i++)
            key[i] = rand() % 256;

        printf("%ld ", t);
        for (int i = 0; i < KEYSIZE; i++)
            printf("%02x", key[i]);
        printf("\n");
    }

    return 0;
}

