#!/usr/bin/env python3

import argparse
import sys
from passlib.hash import sha512_crypt


def parse_arguments():
    """Prepares the argument parser."""
    parser = argparse.ArgumentParser(
        description="Verify SHA-512 hashed password against plaintext.",
        conflict_handler="resolve")
    parser.add_argument('--password', '-p', required=True,
        help='Plaintext password to verify.')
    parser.add_argument('--hash', '-h', required=True,
        help='SHA-512 hash.')
    return parser.parse_args()


def verify_password(password, hash):
    """Verifies a plaintext password against a SHA-512 hash."""
    try:
        return sha512_crypt.verify(password, hash)
    except ValueError as e:
        print(f"[ERROR] Invalid hash format: {e}")
        return False


def main():
    args = parse_arguments()
    if verify_password(args.password, args.hash):
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
