# backend/modules/classic_ciphers.py
import numpy as np

def caesar_encrypt(text: str, shift: int) -> str:
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def caesar_decrypt(text: str, shift: int) -> str:
    return caesar_encrypt(text, -shift)

def vigenere_encrypt(text: str, key: str) -> str:
    key = key.lower()
    result = ""
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('a')
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(text: str, key: str) -> str:
    key = key.lower()
    result = ""
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('a')
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base - shift + 26) % 26 + base)
            key_index += 1
        else:
            result += char
    return result

def rot13(text: str) -> str:
    return caesar_encrypt(text, 13)

def reverse_text(text: str) -> str:
    return text[::-1]

# Playfair Cipher

def create_playfair_matrix(key):
    key = key.upper().replace("J", "I").replace(" ", "")
    matrix = []
    used = set()
    for char in key:
        if char not in used:
            matrix.append(char)
            used.add(char)
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in used:
            matrix.append(char)
            used.add(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_playfair_position(matrix, char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j
    return None

def preprocess_playfair_text(text):
    text = text.upper().replace("J", "I").replace(" ", "")
    i = 0
    result = ""
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else "X"
        if a == b:
            result += a + "X"
            i += 1
        else:
            result += a + b
            i += 2
    if len(result) % 2 != 0:
        result += "X"
    return result

def playfair_encrypt(text, key):
    matrix = create_playfair_matrix(key)
    text = preprocess_playfair_text(text)
    result = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        row1, col1 = find_playfair_position(matrix, a)
        row2, col2 = find_playfair_position(matrix, b)

        if row1 == row2:
            result += matrix[row1][(col1 + 1) % 5]
            result += matrix[row2][(col2 + 1) % 5]
        elif col1 == col2:
            result += matrix[(row1 + 1) % 5][col1]
            result += matrix[(row2 + 1) % 5][col2]
        else:
            result += matrix[row1][col2]
            result += matrix[row2][col1]

    return result

def playfair_decrypt(text, key):
    matrix = create_playfair_matrix(key)
    result = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        row1, col1 = find_playfair_position(matrix, a)
        row2, col2 = find_playfair_position(matrix, b)

        if row1 == row2:
            result += matrix[row1][(col1 - 1) % 5]
            result += matrix[row2][(col2 - 1) % 5]
        elif col1 == col2:
            result += matrix[(row1 - 1) % 5][col1]
            result += matrix[(row2 - 1) % 5][col2]
        else:
            result += matrix[row1][col2]
            result += matrix[row2][col1]

    return result

#---Hill Cipher---

def mod_inverse_matrix(matrix, modulus):
    det = int(np.round(np.linalg.det(matrix)))
    det_inv = pow(det % modulus, -1, modulus)
    matrix_mod_inv = (
        det_inv * np.round(det * np.linalg.inv(matrix)).astype(int) % modulus
    )
    return matrix_mod_inv

def text_to_matrix(text, size):
    text = text.upper().replace(" ", "")
    while len(text) % size != 0:
        text += "X"  # pad with X
    chunks = [text[i:i+size] for i in range(0, len(text), size)]
    vectors = []
    for chunk in chunks:
        vector = [ord(c) - ord('A') for c in chunk]
        vectors.append(vector)
    return np.array(vectors).T

def matrix_to_text(matrix):
    matrix = matrix.T
    text = ""
    for row in matrix:
        text += ''.join(chr(int(round(num)) % 26 + ord('A')) for num in row)
    return text

def hill_encrypt(text, key_str):
    key_str = key_str.upper().replace(" ", "")
    if len(key_str) != 9:
        return "[Hill Cipher Error] Key must be 9 letters (3x3 matrix)"
    key_matrix = np.array([ord(c) - ord('A') for c in key_str]).reshape(3, 3)
    vec = text_to_matrix(text, 3)
    encrypted = np.dot(key_matrix, vec) % 26
    return matrix_to_text(encrypted)

def hill_decrypt(cipher_text, key_str):
    key_str = key_str.upper().replace(" ", "")
    if len(key_str) != 9:
        return "[Hill Cipher Error] Key must be 9 letters (3x3 matrix)"
    key_matrix = np.array([ord(c) - ord('A') for c in key_str]).reshape(3, 3)
    try:
        inverse_key = mod_inverse_matrix(key_matrix, 26)
    except Exception as e:
        return f"[Hill Cipher Error] Cannot inverse matrix: {e}"
    vec = text_to_matrix(cipher_text, 3)
    decrypted = np.dot(inverse_key, vec) % 26
    return matrix_to_text(decrypted)


# ======= Rail Fence Cipher =======

def rail_fence_encrypt(text, key):
    if not key.isdigit():
        return "[Rail Fence Error] Key must be a number."
    
    rails = int(key)
    if rails < 2:
        return "[Rail Fence Error] Key must be >= 2"
    
    fence = ['' for _ in range(rails)]
    rail = 0
    direction = 1

    for char in text:
        fence[rail] += char
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1

    return ''.join(fence)

def rail_fence_decrypt(cipher, key):
    if not key.isdigit():
        return "[Rail Fence Error] Key must be a number."
    
    rails = int(key)
    if rails < 2:
        return "[Rail Fence Error] Key must be >= 2"

    # Step 1: mark the zig-zag path
    zigzag = [['\n' for _ in range(len(cipher))] for _ in range(rails)]
    rail, direction = 0, 1
    for i in range(len(cipher)):
        zigzag[rail][i] = '*'
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1

    # Step 2: fill the cipher text in zigzag
    idx = 0
    for r in range(rails):
        for c in range(len(cipher)):
            if zigzag[r][c] == '*' and idx < len(cipher):
                zigzag[r][c] = cipher[idx]
                idx += 1

    # Step 3: read the zig-zag to decrypt
    result = ''
    rail, direction = 0, 1
    for i in range(len(cipher)):
        result += zigzag[rail][i]
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1

    return result

# ======= Baconian Cipher (Stable A/B Dictionary for A-Z) =======

from string import ascii_uppercase
from itertools import product

# Dynamically generate all 26 unique 5-letter A/B patterns
def _generate_baconian_dict():
    combos = [''.join(p) for p in product('AB', repeat=5)]
    combos = combos[:26]  # First 26 unique combinations
    return dict(zip(ascii_uppercase, combos))

_baconian_dict = _generate_baconian_dict()
_reverse_baconian = {v: k for k, v in _baconian_dict.items()}

def baconian_encrypt(text):
    text = text.upper()
    encoded = []
    for char in text:
        if char in _baconian_dict:
            encoded.append(_baconian_dict[char])
    return ' '.join(encoded)

def baconian_decrypt(code):
    code = code.upper().replace(' ', '')
    if len(code) % 5 != 0:
        return "[Baconian Error] Code length must be a multiple of 5"
    
    decoded = ''
    for i in range(0, len(code), 5):
        chunk = code[i:i+5]
        decoded += _reverse_baconian.get(chunk, '?')  # ? if unknown pattern
    return decoded

#---one time pad

def otp_encrypt(plaintext: str, key: str) -> str:
    if len(key) < len(plaintext):
        return "[OTP Error] Key must be at least as long as the plaintext"
    
    ciphertext = ''.join(
        chr(ord(p) ^ ord(k)) for p, k in zip(plaintext, key)
    )
    return ciphertext.encode('latin1').hex()  # send as hex for safe transport

def otp_decrypt(ciphertext_hex: str, key: str) -> str:
    try:
        ciphertext = bytes.fromhex(ciphertext_hex).decode('latin1')
        if len(key) < len(ciphertext):
            return "[OTP Error] Key must be at least as long as the ciphertext"
        
        plaintext = ''.join(
            chr(ord(c) ^ ord(k)) for c, k in zip(ciphertext, key)
        )
        return plaintext
    except Exception as e:
        return f"[OTP Decrypt Error] {e}"

#---ZigZag Cipher

def zigzag_encrypt(text: str, depth: int) -> str:
    if depth <= 1:
        return text

    rails = ['' for _ in range(depth)]
    row, direction = 0, 1

    for char in text:
        rails[row] += char
        row += direction
        if row == 0 or row == depth - 1:
            direction *= -1

    return ''.join(rails)

def zigzag_decrypt(ciphertext: str, depth: int) -> str:
    if depth <= 1:
        return ciphertext

    pattern = [0] * len(ciphertext)
    index, direction = 0, 1

    for i in range(len(ciphertext)):
        pattern[i] = index
        index += direction
        if index == 0 or index == depth - 1:
            direction *= -1

    rails = ['' for _ in range(depth)]
    rail_lengths = [pattern.count(r) for r in range(depth)]

    k = 0
    for r in range(depth):
        for _ in range(rail_lengths[r]):
            rails[r] += ciphertext[k]
            k += 1

    result = ''
    rail_indices = [0] * depth
    for i in range(len(ciphertext)):
        r = pattern[i]
        result += rails[r][rail_indices[r]]
        rail_indices[r] += 1

    return result

#A1Z26 Standard Algo
def a1z26_encode_standard(text: str) -> str:
    return ' '.join(str(ord(c.upper()) - 64) for c in text if c.isalpha())

def a1z26_decode_standard(encoded: str) -> str:
    try:
        numbers = encoded.split()
        return ''.join(chr(int(n) + 64).lower() for n in numbers if n.isdigit())
    except Exception as e:
        return f"[A1Z26 Decode Error] {e}"


# Advanced A1Z26 Encode with optional separator
def a1z26_encode_advanced(text: str, sep: str = "-") -> str:
    return sep.join(str(ord(c.upper()) - 64) for c in text if c.isalpha())

def a1z26_decode_advanced(encoded: str, sep: str = "-") -> str:
    try:
        numbers = encoded.split(sep)
        return ''.join(chr(int(n) + 64).lower() for n in numbers if n.strip().isdigit())
    except Exception as e:
        return f"[A1Z26 Advanced Decode Error] {e}"



# Optional: test block
if __name__ == "__main__":
    sample = "HelloWorld"
    print("Caesar (shift 3):", caesar_encrypt(sample, 3))
    print("Caesar Decrypt:", caesar_decrypt(caesar_encrypt(sample, 3), 3))
    print("Vigenère (key='key'):", vigenere_encrypt(sample, "key"))
    print("Vigenère Decrypt:", vigenere_decrypt(vigenere_encrypt(sample, "key"), "key"))
    print("ROT13:", rot13(sample))
    print("Reversed:", reverse_text(sample))
