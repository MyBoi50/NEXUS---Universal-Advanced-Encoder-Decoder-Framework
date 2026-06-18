# backend/modules/crypto/aes_module.py

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Protocol.KDF import PBKDF2
import base64

BLOCK_SIZE = 16  # AES block size in bytes
KEY_LEN = 32     # For AES-256

def pad(text: bytes) -> bytes:
    padding_len = BLOCK_SIZE - len(text) % BLOCK_SIZE
    return text + bytes([padding_len] * padding_len)

def unpad(text: bytes) -> bytes:
    padding_len = text[-1]
    return text[:-padding_len]

def derive_key(password: str, salt: bytes) -> bytes:
    return PBKDF2(password, salt, dkLen=KEY_LEN, count=100_000)

def aes_encrypt(plaintext: str, password: str) -> str:
    try:
        salt = get_random_bytes(16)
        key = derive_key(password, salt)
        iv = get_random_bytes(BLOCK_SIZE)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        ciphertext = cipher.encrypt(pad(plaintext.encode()))
        result = base64.b64encode(salt + iv + ciphertext).decode()
        return result
    except Exception as e:
        return f"[AES Encrypt Error] {e}"

def aes_decrypt(b64_ciphertext: str, password: str) -> str:
    try:
        data = base64.b64decode(b64_ciphertext)
        salt = data[:16]
        iv = data[16:32]
        ciphertext = data[32:]
        key = derive_key(password, salt)
        cipher = AES.new(key, AES.MODE_CBC, iv)
        plaintext = unpad(cipher.decrypt(ciphertext)).decode()
        return plaintext
    except Exception as e:
        return f"[AES Decrypt Error] {e}"

# Optional test
if __name__ == "__main__":
    msg = "Hello Mihir AES Test"
    password = "supersecret"
    encrypted = aes_encrypt(msg, password)
    print("Encrypted AES:", encrypted)
    print("Decrypted AES:", aes_decrypt(encrypted, password))
