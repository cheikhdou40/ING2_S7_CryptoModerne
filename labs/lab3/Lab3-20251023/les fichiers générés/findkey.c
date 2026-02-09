#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <openssl/evp.h>

#define KEYSIZE 16

void xor_block(unsigned char *out,
               const unsigned char *a,
               const unsigned char *b)
{
    for (int i = 0; i < 16; i++)
        out[i] = a[i] ^ b[i];
}

int decrypt_block_ecb(const unsigned char *key,
                      const unsigned char *cipher,
                      unsigned char *plain)
{
    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();
    int len = 0, outlen = 0;

    if (!ctx) return 0;

    EVP_DecryptInit_ex(ctx, EVP_aes_128_ecb(), NULL, key, NULL);
    EVP_CIPHER_CTX_set_padding(ctx, 0);

    EVP_DecryptUpdate(ctx, plain, &len, cipher, 16);
    outlen = len;

    EVP_DecryptFinal_ex(ctx, plain + outlen, &len);

    EVP_CIPHER_CTX_free(ctx);
    return 1;
}

int main(int argc, char **argv)
{
    if (argc != 5) {
        printf("Usage: %s iv.bin c1.bin start_time end_time\n", argv[0]);
        return 1;
    }

    unsigned char iv[16], c1[16];

    FILE *f;
    f = fopen(argv[1], "rb");
    if (!f) { perror("iv.bin"); return 1; }
    fread(iv, 1, 16, f);
    fclose(f);

    f = fopen(argv[2], "rb");
    if (!f) { perror("c1.bin"); return 1; }
    fread(c1, 1, 16, f);
    fclose(f);

    long start = atol(argv[3]);
    long end   = atol(argv[4]);

    for (long t = start; t <= end; t++) {

        unsigned char key[KEYSIZE];
        srand((unsigned int)t);
        for (int i = 0; i < KEYSIZE; i++)
            key[i] = rand() % 256;

        unsigned char decrypted[16];
        decrypt_block_ecb(key, c1, decrypted);

        unsigned char recovered[16];
        xor_block(recovered, decrypted, iv);

        /* Test du header PDF : "%PDF" */
        if (recovered[0] == 0x25 &&  /* % */
            recovered[1] == 0x50 &&  /* P */
            recovered[2] == 0x44 &&  /* D */
            recovered[3] == 0x46) {  /* F */

            printf("KEY FOUND!\n");
            printf("Time: %ld\n", t);
            printf("Key: ");
            for (int i = 0; i < 16; i++)
                printf("%02x", key[i]);
            printf("\n");

            printf("Recovered first bytes: %02x %02x %02x %02x\n",
                   recovered[0], recovered[1],
                   recovered[2], recovered[3]);

            return 0;
        }
    }

    printf("Key not found in range.\n");
    return 1;
}
