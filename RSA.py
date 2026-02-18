import random

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def mod_inverse(e, phi):
    # Extended Euclidean Algorithm
    def egcd(a, b):
        if a == 0:
            return (b, 0, 1)
        else:
            g, y, x = egcd(b % a, a)
            return (g, x - (b // a) * y, y)
    g, x, y = egcd(e, phi)
    if g != 1:
        raise Exception('No modular inverse')
    else:
        return x % phi

def generate_keypair(p, q):
    n = p * q
    phi = (p-1) * (q-1)

    # Choose e
    e = random.randrange(2, phi)
    while gcd(e, phi) != 1:
        e = random.randrange(2, phi)

    # Compute d
    d = mod_inverse(e, phi)

    return ((e, n), (d, n))

def encrypt(public_key, plaintext):
    e, n = public_key
    return [pow(ord(char), e, n) for char in plaintext]

def decrypt(private_key, ciphertext):
    d, n = private_key
    return ''.join([chr(pow(char, d, n)) for char in ciphertext])

# Example usage
p = 61
q = 53
public, private = generate_keypair(p, q)

message = input("Enter your message: ")
encrypted_msg = encrypt(public, message)
decrypted_msg = decrypt(private, encrypted_msg)

print("Public Key:", public)
print("Private Key:", private)
print("Original Message:", message)
print("Encrypted:", encrypted_msg)
print("Decrypted:", decrypted_msg)