# backend/modules/crypto/hkdf.py

from Crypto.Protocol.KDF import HKDF
from Crypto.Hash import SHA256
import base64

def derive_hkdf_key(secret: str, salt: str = "", length: int = 32) -> str:
    try:
        derived = HKDF(master=secret.encode(), key_len=length, salt=salt.encode(), hashmod=SHA256)
        return base64.b64encode(derived).decode()
    except Exception as e:
        return f"[HKDF Error] {e}"

# Optional test
if __name__ == "__main__":
    secret = "MihirMasterSecret"
    salt = "CustomSalt"
    print("HKDF Derived Key:", derive_hkdf_key(secret, salt))
