# RSA decrypter: public key (n=91, e=5), private key d=29
# Encoding: A=1, B=2, ..., Z=26, space=27

n, e, d = 91, 5, 29

# Lookup tables
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "
num_to_char = {i: ch for i, ch in enumerate(LETTERS, start=1)}

def decrypt(cipher):
    message = ""
    for c in cipher:
        if not 0 <= c < n:
            raise ValueError(f"{c} is outside the range 0 to {n - 1}")
        m = pow(c, d, n)          # M = C^d mod n
        if m not in num_to_char:
            raise ValueError(f"{c} decrypts to {m}, which is not a letter or space")
        message += num_to_char[m]
    return message

def main():
    text = input("Enter ciphertext numbers (space or comma separated): ")
    try:
        cipher = [int(x) for x in text.replace(",", " ").split()]
        print("Decrypted message:", decrypt(cipher))
    except ValueError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()
