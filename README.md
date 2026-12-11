# XOR Decryption Tool

A small Python program for the XOR Decryption.
It decrypts a hex-encoded ciphertext that was encrypted with a single-byte XOR key.

## Requirements

- Python 3.6 or newer
- No external libraries

## How to run

Interactive mode:

```bash
python3 xor_decrypt.py
```

```
Enter XOR key: 42
Enter ciphertext (HEX): 69796f5152455875444f4f4e59754b75414f5357

Decrypted message: CSE{xor_needs_a_key}
```

Non-interactive mode:

```bash
python3 xor_decrypt.py --key 42 --cipher 69796f5152455875444f4f4e59754b75414f5357
```

The key can be written as decimal (`42`), hex (`2a` or `0x2a`), or a single character (`*`).
Spaces in the hex ciphertext are ignored.

## How it works

1. The key is parsed into an integer from 0 to 255.
2. The hex ciphertext is converted to bytes.
3. Every byte is XORed with the key.
4. The result is shown as text.

XOR is its own inverse: `(plaintext ^ key) ^ key = plaintext`, so the same
operation encrypts and decrypts.

## Tests

Example 1 (challenge ciphertext, key 42):

```
Enter XOR key: 42
Enter ciphertext (HEX): 69796f5152455875444f4f4e59754b75414f5357
Decrypted message: CSE{xor_needs_a_key}
```

Example 2 (different key and message, key 0x5a):

```
Enter XOR key: 0x5a
Enter ciphertext (HEX): 19091f21293f3935343e052e3f292e05353127
Decrypted message: CSE{second_test_ok}
```

Example 3 (single-character key, non-interactive):

```
python3 xor_decrypt.py --key '*' --cipher 424f4646450a5d4558464e
Decrypted message: hello world
```
