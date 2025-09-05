# q1_cipher.py
# Encryption and decryption program for Q1

def shift_char(c, shift):
    """Shift a character by 'shift' positions, wrapping around the alphabet."""
    if c.islower():
        base = ord('a')
        return chr((ord(c) - base + shift) % 26 + base)
    elif c.isupper():
        base = ord('A')
        return chr((ord(c) - base + shift) % 26 + base)
    else:
        return c  # Non-alphabetic characters remain unchanged


def encrypt_text(text, shift1, shift2):
    """Encrypt text based on given shift rules."""
    encrypted = ""
    for c in text:
        if c.islower():
            if c <= 'm':  # first half
                encrypted += shift_char(c, shift1 * shift2)
            else:  # second half
                encrypted += shift_char(c, -(shift1 + shift2))
        elif c.isupper():
            if c <= 'M':  # first half
                encrypted += shift_char(c, -shift1)
            else:  # second half
                encrypted += shift_char(c, shift2 ** 2)
        else:
            encrypted += c  # numbers, spaces, punctuation stay
    return encrypted


def decrypt_text(text, shift1, shift2):
    """Decrypt text using reverse logic."""
    decrypted = ""
    for c in text:
        if c.islower():
            if c <= 'm':
                decrypted += shift_char(c, -(shift1 * shift2))
            else:
                decrypted += shift_char(c, shift1 + shift2)
        elif c.isupper():
            if c <= 'M':
                decrypted += shift_char(c, shift1)
            else:
                decrypted += shift_char(c, -(shift2 ** 2))
        else:
            decrypted += c
    return decrypted


def verify_files(original_file, decrypted_file):
    """Check if decrypted text matches the original."""
    with open(original_file, "r") as f:
        original = f.read()
    with open(decrypted_file, "r") as f:
        decrypted = f.read()

    if original == decrypted:
        print("Decryption successful! The decrypted text matches the original.")
    else:
        print("Decryption failed! The files do not match.")


def main():
    shift1 = int(input("Enter shift1: "))
    shift2 = int(input("Enter shift2: "))

    # Read raw text
    with open("raw_text.txt", "r") as f:
        raw_text = f.read()

    # Encrypt
    encrypted_text = encrypt_text(raw_text, shift1, shift2)
    with open("encrypted_text.txt", "w") as f:
        f.write(encrypted_text)
    print("Encryption complete! See encrypted_text.txt")

    # Decrypt
    decrypted_text = decrypt_text(encrypted_text, shift1, shift2)
    with open("decrypted_text.txt", "w") as f:
        f.write(decrypted_text)
    print("Decryption complete! See decrypted_text.txt")

    # Verify
    verify_files("raw_text.txt", "decrypted_text.txt")


if __name__ == "__main__":
    main()
