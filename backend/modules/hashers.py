# backend/modules/hashers.py

import hashlib
import hmac
import zlib
import crcmod
import base64

from Crypto.Hash import RIPEMD160, SHA3_224, SHA3_256, SHA3_384, SHA3_512


def hash_md5(text: str) -> str:
    return hashlib.md5(text.encode()).hexdigest()

def hash_sha1(text: str) -> str:
    return hashlib.sha1(text.encode()).hexdigest()

def hash_sha224(text: str) -> str:
    return hashlib.sha224(text.encode()).hexdigest()

def hash_sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()

def hash_sha384(text: str) -> str:
    return hashlib.sha384(text.encode()).hexdigest()

def hash_sha512(text: str) -> str:
    return hashlib.sha512(text.encode()).hexdigest()

def hash_sha3_224(text: str) -> str:
    return SHA3_224.new(data=text.encode()).hexdigest()

def hash_sha3_256(text: str) -> str:
    return SHA3_256.new(data=text.encode()).hexdigest()

def hash_sha3_384(text: str) -> str:
    return SHA3_384.new(data=text.encode()).hexdigest()

def hash_sha3_512(text: str) -> str:
    return SHA3_512.new(data=text.encode()).hexdigest()

def hash_ripemd160(text: str) -> str:
    return RIPEMD160.new(data=text.encode()).hexdigest()

def hash_crc32(text: str) -> str:
    return format(zlib.crc32(text.encode()) & 0xFFFFFFFF, '08x')

def hash_crc16(text: str) -> str:
    crc16_func = crcmod.predefined.mkCrcFun('crc-16')
    return format(crc16_func(text.encode()), '04x')

def hmac_sha256(text: str, key: str) -> str:
    try:
        h = hmac.new(key.encode(), text.encode(), hashlib.sha256)
        return base64.b64encode(h.digest()).decode()
    except Exception as e:
        return f"[HMAC Error] {str(e)}"

# Optional tests
if __name__ == "__main__":
    msg = "mihir123"
    key = "secret"
    print("MD5:", hash_md5(msg))
    print("SHA1:", hash_sha1(msg))
    print("SHA256:", hash_sha256(msg))
    print("SHA3-256:", hash_sha3_256(msg))
    print("RIPEMD160:", hash_ripemd160(msg))
    print("CRC16:", hash_crc16(msg))
    print("CRC32:", hash_crc32(msg))
    print("HMAC-SHA256:", hmac_sha256(msg, key))
