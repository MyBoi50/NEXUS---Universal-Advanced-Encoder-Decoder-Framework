# NEXUS

## Universal Advanced Encoder & Decoder Framework

### Overview

NEXUS is a comprehensive cybersecurity and cryptography toolkit that provides a unified platform for encoding, decoding, encryption, hashing, key derivation, and classical cipher operations.

The framework integrates over 42 algorithms across multiple domains including modern cryptography, classical cryptography, encoding systems, hash functions, key exchange mechanisms, and data transformation techniques.

Designed for cybersecurity students, digital forensics professionals, CTF participants, penetration testers, researchers, and educators, NEXUS simplifies working with a large collection of encoding and cryptographic algorithms through a single web-based interface.

---

## Features

### Base Encodings

- Base16
- Base32
- Base58
- Base64
- Base91
- Base122
- Base2048
- URL Encoding
- Hex Encoding

### Binary & Character Encodings

- Binary
- ASCII
- ASCII Codes
- Text Transformations

### Classical Ciphers

- Caesar Cipher
- ROT13
- Vigenère Cipher
- Playfair Cipher
- Hill Cipher
- Rail Fence Cipher
- Baconian Cipher
- One Time Pad (OTP)
- ZigZag Cipher
- A1Z26 Standard
- A1Z26 Advanced

### Alternative Representations

- Morse Code
- LeetSpeak

### Hashing Algorithms

- MD5
- SHA1
- SHA224
- SHA256
- SHA384
- SHA512
- SHA3-224
- SHA3-256
- SHA3-384
- SHA3-512
- RIPEMD160
- CRC16
- CRC32

### Message Authentication

- HMAC-SHA256

### Key Derivation

- HKDF

### Modern Cryptography

- AES-256 Encryption
- RSA
- ECC
- DSA
- Diffie-Hellman

### Utility Functions

- Reverse Text
- Try-All Mode
- Multi-Algorithm Processing
- Web-Based Interface
- REST API Support

---

## System Architecture

```text
User Input
     │
     ▼
Frontend Interface
     │
     ▼
Flask REST API
     │
     ▼
────────────────────────────
 Encoding Engine
 Cipher Engine
 Hash Engine
 Crypto Engine
 Utility Engine
────────────────────────────
     │
     ▼
Processed Output
```

---

## Technology Stack

### Backend

- Python
- Flask
- Flask-CORS

### Frontend

- HTML5
- CSS3
- JavaScript

### Cryptography Libraries

- PyCryptodome
- ECIES
- CRCMOD
- Base58
- Base91
- Base2048

### Scientific Libraries

- NumPy

---

## Supported Categories

| Category | Algorithms |
|-----------|-----------|
| Base Encodings | 7+ |
| Classical Ciphers | 10+ |
| Hash Functions | 12+ |
| Cryptographic Algorithms | 5+ |
| Key Derivation | HKDF |
| Authentication | HMAC |
| Utility Encoders | ASCII, Binary, Morse, Leet |

**Total Algorithms Implemented:** 42+

---

## Installation

### Clone Repository

```bash
git clone (Repo Link)
cd Repo
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Backend

```bash
python main.py
```

### Open Frontend

```bash
index.html
```

---

## Usage

### Encoding

1. Enter text
2. Select algorithm
3. Click Encode

### Decoding

1. Enter encoded text
2. Select algorithm
3. Click Decode

### Try All

The Try-All feature automatically applies all supported algorithms and displays results for rapid analysis.

---

## Applications

### Cybersecurity

- CTF Challenges
- Malware Analysis
- Payload Encoding
- Obfuscation Analysis

### Digital Forensics

- Artifact Decoding
- Evidence Analysis
- Data Transformation

### Education

- Cryptography Learning
- Algorithm Demonstration
- Cybersecurity Training

### Research

- Encoding Comparison
- Cipher Analysis
- Cryptographic Experiments

---

## Skills Demonstrated

- Cryptography
- Secure Software Development
- Python Development
- Flask API Design
- Frontend Development
- Algorithm Engineering
- Data Encoding Systems
- Cybersecurity Tool Development

---

## Future Enhancements

- GUI Desktop Application
- Drag & Drop File Support
- Batch Processing
- API Authentication
- Plugin Architecture
- Quantum Resistant Algorithms
- Post-Quantum Cryptography
- Automatic Algorithm Detection

---

## Author

### Mihir P. Soman

Cybersecurity | Digital Forensics | AI Research

LinkedIn:
https://www.linkedin.com/in/mihir-soman

GitHub:
https://github.com/MyBoi50

---

## Disclaimer

This project is intended for educational, research, cybersecurity training, digital forensics, and authorized security testing purposes only.

Users are responsible for complying with applicable laws and regulations.
