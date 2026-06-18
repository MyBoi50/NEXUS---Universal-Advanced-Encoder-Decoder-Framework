# backend/modules/crypto/dsa_dh_hmac.py

from Crypto.PublicKey import DSA
from Crypto.Signature import DSS
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes
from Crypto.Protocol.KDF import HKDF
from Crypto.PublicKey import DSA, ECC
from Crypto.Random.random import randint
import hmac
import hashlib
import base64

# ======= DSA (Digital Signature Algorithm) =======

def generate_dsa_keypair(bits: int = 2048) -> tuple[str, str]:
    key = DSA.generate(bits)
    private_key = key.export_key().decode()
    public_key = key.publickey().export_key().decode()
    return public_key, private_key

def dsa_sign(message: str, private_key_str: str) -> str:
    try:
        key = DSA.import_key(private_key_str)
        h = SHA256.new(message.encode())
        signer = DSS.new(key, 'fips-186-3')
        signature = signer.sign(h)
        return base64.b64encode(signature).decode()
    except Exception as e:
        return f"[DSA Sign Error] {e}"

def dsa_verify(message: str, signature_b64: str, public_key_str: str) -> bool:
    try:
        key = DSA.import_key(public_key_str)
        h = SHA256.new(message.encode())
        verifier = DSS.new(key, 'fips-186-3')
        signature = base64.b64decode(signature_b64)
        verifier.verify(h, signature)
        return True
    except Exception:
        return False

# ======= DH (Diffie-Hellman) Shared Secret Key =======

def generate_dh_shared_secret() -> tuple[int, int, int, int]:
    p = 23  # Use a larger prime in real use
    g = 5
    a = randint(1, p-1)
    A = pow(g, a, p)
    return p, g, a, A  # Return parameters and public A

def compute_dh_secret(p: int, g: int, private_a: int, public_b: int) -> int:
    return pow(public_b, private_a, p)

# ======= HMAC (SHA256-based) — for completeness =======

def compute_hmac(message: str, key: str) -> str:
    return hmac.new(key.encode(), message.encode(), hashlib.sha256).hexdigest()

# Optional test block
if __name__ == "__main__":
    # --- DSA ---
    pub, priv = generate_dsa_keypair()
    msg = "DSA message Mihir"
    sig = dsa_sign(msg, priv)
    print("Signature:", sig)
    print("Verification:", dsa_verify(msg, sig, pub))

    # --- DH ---
    p, g, a, A = generate_dh_shared_secret()
    _, _, b, B = generate_dh_shared_secret()
    shared_secret_1 = compute_dh_secret(p, g, a, B)
    shared_secret_2 = compute_dh_secret(p, g, b, A)
    print("Shared Secret A:", shared_secret_1)
    print("Shared Secret B:", shared_secret_2)

    # --- HMAC ---
    print("HMAC:", compute_hmac("secure message", "secretkey"))
