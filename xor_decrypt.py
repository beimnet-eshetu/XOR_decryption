#!/usr/bin/env python3
"""
XOR Decryption Tool
Decrypts a hex-encoded ciphertext that was encrypted with a single-byte XOR key.

Usage (interactive):
    python3 xor_decrypt.py

Usage (non-interactive, handy for testing):
    python3 xor_decrypt.py --key 42 --cipher 4b595e5f...
"""

import argparse
import sys


def parse_key(raw: str) -> int:
    """Convert the user's key text into an integer from 0 to 255.

    Accepts decimal ("42"), hex ("0x2a" or "2a"), or a single
    character ("*").
    """
    raw = raw.strip()
    if len(raw) == 1 and not raw.isdigit():
        key = ord(raw)                      # single character, e.g. "*"
    elif raw.isdigit():
        key = int(raw)                      # plain digits are decimal, e.g. "42"
    else:
        try:
            key = int(raw, 0)               # "0x2a" style
        except ValueError:
            key = int(raw, 16)              # bare hex such as "2a" or "FF"
    if not 0 <= key <= 255:
        raise ValueError("Key must fit in one byte (0-255).")
    return key


def hex_to_bytes(hex_text: str) -> bytes:
    """Convert a hex string into raw bytes, ignoring spaces and newlines."""
    cleaned = "".join(hex_text.split())
    if cleaned.lower().startswith("0x"):
        cleaned = cleaned[2:]
    return bytes.fromhex(cleaned)           # raises ValueError on bad hex


def xor_decrypt(data: bytes, key: int) -> bytes:
    """XOR every byte with the key.

    XOR is its own inverse: (P ^ K) ^ K == P, so the same function
    both encrypts and decrypts.
    """
    return bytes(b ^ key for b in data)


def main() -> int:
    parser = argparse.ArgumentParser(description="Single-byte XOR decryption tool")
    parser.add_argument("--key", help="XOR key (0-255, 0xNN, or one character)")
    parser.add_argument("--cipher", help="Ciphertext as a hex string")
    args = parser.parse_args()

    try:
        # Use command-line values if given, otherwise ask the user.
        key_text = args.key if args.key is not None else input("Enter XOR key: ")
        cipher_text = (
            args.cipher if args.cipher is not None else input("Enter ciphertext (HEX): ")
        )

        key = parse_key(key_text)
        cipher_bytes = hex_to_bytes(cipher_text)
    except ValueError as err:
        print(f"Input error: {err}", file=sys.stderr)
        return 1

    plain = xor_decrypt(cipher_bytes, key)

    # errors="replace" keeps the program from crashing if a wrong key
    # produces bytes that are not valid text.
    print(f"\nDecrypted message: {plain.decode('utf-8', errors='replace')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
