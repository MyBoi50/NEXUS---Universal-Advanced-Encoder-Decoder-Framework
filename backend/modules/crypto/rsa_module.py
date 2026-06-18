# backend/modules/crypto/rsa_module.py

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Random import get_random_bytes
import base64

def generate_rsa_keypair(bits: int = 2048) -> tuple[str, str]:
    key = RSA.generate(bits)
    private_key = key.export_key().decode()
    public_key = key.publickey().export_key().decode()
    return public_key, private_key

def rsa_encrypt(plaintext: str, public_key_str: str) -> str:
    try:
        public_key = RSA.import_key(public_key_str.encode())
        cipher = PKCS1_OAEP.new(public_key)
        encrypted_data = cipher.encrypt(plaintext.encode())
        return base64.b64encode(encrypted_data).decode()
    except Exception as e:
        return f"[RSA Encrypt Error] {e}"

def rsa_decrypt(ciphertext_b64: str, private_key_str: str) -> str:
    try:
        private_key = RSA.import_key(private_key_str.encode())
        cipher = PKCS1_OAEP.new(private_key)
        decrypted_data = cipher.decrypt(base64.b64decode(ciphertext_b64))
        return decrypted_data.decode()
    except Exception as e:
        return f"[RSA Decrypt Error] {e}"

# Optional test
if __name__ == "__main__":
    pub, priv = generate_rsa_keypair()
    msg = "Hello RSA Mihir"
    encrypted = rsa_encrypt(msg, pub)
    print("Encrypted:", encrypted)
    print("Decrypted:", rsa_decrypt(encrypted, priv))
