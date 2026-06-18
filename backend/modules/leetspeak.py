# backend/modules/leetspeak.py

LEET_DICT = {
    'A': '4',  'B': '8',  'C': '<',  'D': '[)', 'E': '3',
    'F': '|=', 'G': '6',  'H': '#',  'I': '1',  'J': '_|',
    'K': '|<', 'L': '1',  'M': '/\\/\\', 'N': '|\\|', 'O': '0',
    'P': '|D', 'Q': '0_', 'R': '|2', 'S': '5',  'T': '7',
    'U': '|_|','V': '\\/', 'W': '\\/\\/', 'X': '><', 'Y': '`/',
    'Z': '2'
}

# Inverse map (basic fallback version)
INVERSE_LEET = {v: k for k, v in LEET_DICT.items()}

def encode_leetspeak(text: str) -> str:
    try:
        return ''.join(LEET_DICT.get(c.upper(), c) for c in text)
    except Exception as e:
        return f"[Leet Encode Error] {e}"

def decode_leetspeak(leet_text: str) -> str:
    try:
        # Naive decoding: simple character substitution
        decoded = ""
        i = 0
        while i < len(leet_text):
            match = False
            for symbol, letter in INVERSE_LEET.items():
                if leet_text[i:i+len(symbol)] == symbol:
                    decoded += letter
                    i += len(symbol)
                    match = True
                    break
            if not match:
                decoded += leet_text[i]
                i += 1
        return decoded
    except Exception as e:
        return f"[Leet Decode Error] {e}"

# Optional test
if __name__ == "__main__":
    sample = "Mihir"
    encoded = encode_leetspeak(sample)
    print("Encoded LeetSpeak:", encoded)
    print("Decoded LeetSpeak:", decode_leetspeak(encoded))
