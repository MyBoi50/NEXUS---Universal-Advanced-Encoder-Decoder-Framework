# backend/modules/crypto/ecc_module.py

from ecies.utils import generate_key
from ecies import encrypt, decrypt
import base64

def generate_ecc_keypair() -> tuple[str, str]:
    key = generate_key()
    private_key = key.to_hex()
    public_key = key.public_key.format(True).hex()
    return public_key, private_key

def ecc_encrypt(plaintext: str, public_key_hex: str) -> str:
    try:
        encrypted_bytes = encrypt(public_key_hex, plaintext.encode())
        return base64.b64encode(encrypted_bytes).decode()
    except Exception as e:
        return f"[ECC Encrypt Error] {e}"

def ecc_decrypt(ciphertext_b64: str, private_key_hex: str) -> str:
    try:
        # Fix base64 padding (add "=" if needed)
        padding = len(ciphertext_b64) % 4
        if padding != 0:
            ciphertext_b64 += "=" * (4 - padding)

        decrypted_bytes = decrypt(private_key_hex, base64.b64decode(ciphertext_b64))
        return decrypted_bytes.decode()
    except Exception as e:
        return f"[ECC Decrypt Error] {e}"

# Optional test block
if __name__ == "__main__":
    pub, priv = generate_ecc_keypair()
    msg = "ECC encryption Mihir"
    encrypted = ecc_encrypt(msg, pub)
    print("Encrypted:", encrypted)
    print("Decrypted:", ecc_decrypt(encrypted, priv))
