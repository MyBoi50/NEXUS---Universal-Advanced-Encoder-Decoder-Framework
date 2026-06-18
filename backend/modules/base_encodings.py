# backend/modules/base_encodings.py
import base64
import urllib.parse
import base64
import base58
import base91
import base2048
import base122

# --- Base16 ---
def encode_base16(text: str) -> str:
    return base64.b16encode(text.encode()).decode()

def decode_base16(encoded: str) -> str:
    return base64.b16decode(encoded.encode()).decode()

# --- URL ---
def url_encode(text: str) -> str:
    return urllib.parse.quote(text)

def url_decode(encoded: str) -> str:
    return urllib.parse.unquote(encoded)

# --- Hex ---
def encode_hex(text: str) -> str:
    return text.encode().hex()

def decode_hex(encoded: str) -> str:
    return bytes.fromhex(encoded).decode()

def encode_base32(text: str) -> str:
    try:
        return base64.b32encode(text.encode()).decode()
    except Exception as e:
        return f"[Base32 Encode Error] {e}"

def decode_base32(encoded: str) -> str:
    try:
        return base64.b32decode(encoded.encode()).decode()
    except Exception as e:
        return f"[Base32 Decode Error] {e}"

def encode_base64(text: str) -> str:
    try:
        return base64.b64encode(text.encode()).decode()
    except Exception as e:
        return f"[Base64 Encode Error] {e}"

def decode_base64(encoded: str) -> str:
    try:
        return base64.b64decode(encoded.encode()).decode()
    except Exception as e:
        return f"[Base64 Decode Error] {e}"

def encode_base58(text: str) -> str:
    try:
        return base58.b58encode(text.encode()).decode()
    except Exception as e:
        return f"[Base58 Encode Error] {e}"

def decode_base58(encoded: str) -> str:
    try:
        return base58.b58decode(encoded.encode()).decode()
    except Exception as e:
        return f"[Base58 Decode Error] {e}"

def encode_base91(text: str) -> str:
    try:
        return base91.encode(text.encode())
    except Exception as e:
        return f"[Base91 Encode Error] {e}"

def decode_base91(encoded: str) -> str:
    try:
        decoded_bytes = base91.decode(encoded)
        return decoded_bytes.decode()
    except Exception as e:
        return f"[Base91 Decode Error] {str(e)}"

# --- Base2048 ---

def encode_base2048(text: str) -> str:
    try:
        byte_data = text.encode('utf-8')
        return base2048.encode(byte_data)
    except Exception as e:
        return f"[Base2048 Encode Error] {e}"

def decode_base2048(encoded: str) -> str:
    try:
        byte_data = base2048.decode(encoded)
        return byte_data.decode('utf-8')
    except Exception as e:
        return f"[Base2048 Decode Error] {e}"

#----Base 122------

def encode_base122(text: str) -> str:
    try:
        byte_data = bytearray(text.encode('utf-8'))
        result = []
        carry = 0
        for i, byte in enumerate(byte_data):
            if byte >= 122:
                result.append(chr(122))
                result.append(chr(byte - 122))
            else:
                result.append(chr(byte))
        return ''.join(result)
    except Exception as e:
        return f"[Base122 Encode Error] {e}"

def decode_base122(encoded: str) -> str:
    try:
        result = bytearray()
        i = 0
        while i < len(encoded):
            if encoded[i] == chr(122):  # flag byte
                i += 1
                result.append(ord(encoded[i]) + 122)
            else:
                result.append(ord(encoded[i]))
            i += 1
        return result.decode('utf-8')
    except Exception as e:
        return f"[Base122 Decode Error] {e}"
    


# Optional: internal test
if __name__ == "__main__":
    test_string = "mihir123"

    print("Base32:", encode_base32(test_string))
    print("Base64:", encode_base64(test_string))
    print("Base58:", encode_base58(test_string))
    print("Base91:", encode_base91(test_string))
    print("Base2048:", encode_base2048(test_string))
    print("Base122:", encode_base122(test_string))
