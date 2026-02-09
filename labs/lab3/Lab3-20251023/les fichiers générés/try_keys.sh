#!/bin/bash

IV=$(xxd -p iv.bin | tr -d '\n')

# Extraire seulement le premier bloc chiffré
dd if=cipher.bin bs=1 count=16 2>/dev/null > c1.bin

while read -r time key; do
    # Déchiffrement d’un seul bloc
    openssl enc -d -aes-128-cbc \
        -K "$key" \
        -iv "$IV" \
        -in c1.bin \
        -out p1.bin 2>/dev/null

    head -c 4 p1.bin | grep -q "%PDF"
    if [ $? -eq 0 ]; then
        echo "[+] KEY FOUND!"
        echo "Time: $time"
        echo "Key: $key"
        exit 0
    fi
done < keys_48h.txt

echo "[-] No valid key found."
