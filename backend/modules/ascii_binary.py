# backend/modules/ascii_binary.py
# ASCII encode: Convert characters to ASCII numbers
def encode_to_ascii(text: str) -> str:
    return ' '.join(str(ord(c)) for c in text)

# ASCII decode: Convert ASCII numbers back to characters
def decode_from_ascii(encoded: str) -> str:
    try:
        return ''.join(chr(int(num)) for num in encoded.split())
    except:
        return "[Invalid ASCII sequence]"

def encode_to_binary(text: str) -> str:
    try:
        return ' '.join(format(ord(char), '08b') for char in text)
    except Exception as e:
        return f"[Binary Encode Error] {e}"

def decode_from_binary(binary_str: str) -> str:
    try:
        chars = binary_str.strip().split()
        return ''.join(chr(int(b, 2)) for b in chars)
    except Exception as e:
        return f"[Binary Decode Error] {e}"

def encode_to_hex(text: str) -> str:
    try:
        return text.encode().hex()
    except Exception as e:
        return f"[Hex Encode Error] {e}"

def decode_from_hex(hex_str: str) -> str:
    try:
        return bytes.fromhex(hex_str).decode()
    except Exception as e:
        return f"[Hex Decode Error] {e}"

def encode_to_ascii_codes(text: str) -> str:
    try:
        return ' '.join(str(ord(char)) for char in text)
    except Exception as e:
        return f"[ASCII Encode Error] {e}"

def decode_from_ascii_codes(ascii_str: str) -> str:
    try:
        nums = ascii_str.strip().split()
        return ''.join(chr(int(n)) for n in nums)
    except Exception as e:
        return f"[ASCII Decode Error] {e}"

# Optional test block (safe to remove or comment out)
if __name__ == "__main__":
    sample = "Mihir"
    print("Binary:", encode_to_binary(sample))
    print("Hex:", encode_to_hex(sample))
    print("ASCII Codes:", encode_to_ascii_codes(sample))
