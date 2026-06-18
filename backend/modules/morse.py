# backend/modules/morse.py

MORSE_DICT = {
    'A': '.-',     'B': '-...',   'C': '-.-.', 
    'D': '-..',    'E': '.',      'F': '..-.',
    'G': '--.',    'H': '....',   'I': '..',
    'J': '.---',   'K': '-.-',    'L': '.-..',
    'M': '--',     'N': '-.',     'O': '---',
    'P': '.--.',   'Q': '--.-',   'R': '.-.',
    'S': '...',    'T': '-',      'U': '..-',
    'V': '...-',   'W': '.--',    'X': '-..-',
    'Y': '-.--',   'Z': '--..',
    '0': '-----',  '1': '.----',  '2': '..---',
    '3': '...--',  '4': '....-',  '5': '.....',
    '6': '-....',  '7': '--...',  '8': '---..',
    '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..',
    "'": '.----.', '!': '-.-.--', '/': '-..-.',
    '(': '-.--.',  ')': '-.--.-', '&': '.-...',
    ':': '---...', ';': '-.-.-.', '=': '-...-',
    '+': '.-.-.',  '-': '-....-', '_': '..--.-',
    '"': '.-..-.', '$': '...-..-', '@': '.--.-.',
    ' ': '/'
}

# Inverse dictionary for decoding
INVERSE_MORSE_DICT = {v: k for k, v in MORSE_DICT.items()}

def encode_morse(text: str) -> str:
    try:
        return ' '.join(MORSE_DICT.get(char.upper(), '?') for char in text)
    except Exception as e:
        return f"[Morse Encode Error] {e}"

def decode_morse(morse_code: str) -> str:
    try:
        words = morse_code.strip().split(' ')
        return ''.join(INVERSE_MORSE_DICT.get(code, '?') for code in words)
    except Exception as e:
        return f"[Morse Decode Error] {e}"

# Optional test
if __name__ == "__main__":
    sample = "Mihir 123"
    encoded = encode_morse(sample)
    print("Encoded Morse:", encoded)
    print("Decoded Morse:", decode_morse(encoded))
