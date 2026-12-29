
import string

ALPHABET = string.ascii_lowercase[:16]

def decrypt_shift(c, key):
    t1 = ALPHABET.index(c)
    t2 = ALPHABET.index(key)
    return ALPHABET[(t1 - t2) % 16]

def b16_decode(encoded):
    decoded = ""

    for i in range(0, len(encoded), 2):
        first = ALPHABET.index(encoded[i])
        second = ALPHABET.index(encoded[i + 1])

        binary = format(first, "04b") + format(second, "04b")
        decoded += chr(int(binary, 2))

    return decoded

enc = "fegdeogdgecoeofccecbcgffcifbcb"

for key in ALPHABET:
    shifted = ""

    for c in enc:
        shifted += decrypt_shift(c, key)

    plaintext = b16_decode(shifted)

    if all(32 <= ord(c) <= 126 for c in plaintext):
        print(f"Key: {key} | Plaintext: {plaintext}")


