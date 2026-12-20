# RSA-style message encrypter
# A-Z -> 2-27, space -> 28
E, N = 19, 99          # public key

def char_to_num(ch):
    if ch == " ":
        return 28
    return ord(ch) - ord("A") + 2

def num_to_char(n):
    return " " if n == 28 else chr(n - 2 + ord("A"))

def encrypt(message):
    message = message.upper()
    return [pow(char_to_num(c), E, N) for c in message]

# Decryption lookup built from the public key (see note 2 below)
DECRYPT_TABLE = {pow(m, E, N): m for m in range(2, 29)}

def decrypt(cipher):
    return "".join(num_to_char(DECRYPT_TABLE[c]) for c in cipher)

if __name__ == "__main__":
    msg = input("Enter message (A-Z and spaces): ")
    cipher = encrypt(msg)
    print("Encrypted:", cipher)
    print("Decrypted:", decrypt(cipher))
