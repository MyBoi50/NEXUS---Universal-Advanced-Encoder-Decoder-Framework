import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))



from flask import Flask, request, jsonify
from flask_cors import CORS
from backend.modules import base_encodings, ascii_binary, classic_ciphers, morse, leetspeak, hashers
from backend.modules.crypto import aes_module, rsa_module, ecc_module, dsa_dh_hmac, hkdf
from backend.modules import classic_ciphers

app = Flask(__name__)
CORS(app)  # Allow frontend to call API

@app.route('/api/process', methods=['POST'])
def process():
    data = request.json
    algo = data.get("algorithm")
    action = data.get("action")
    text = data.get("text")
    key = data.get("key", "")
    public_key = data.get("public_key")
    private_key = data.get("private_key")


    try:
        if algo == "base16":
            result = base_encodings.encode_base16(text) if action == "encode" else base_encodings.decode_base16(text)
        elif algo == "base32":
            result = base_encodings.encode_base32(text) if action == "encode" else base_encodings.decode_base32(text)
        elif algo == "base58":
            result = base_encodings.encode_base58(text) if action == "encode" else base_encodings.decode_base58(text)
        elif algo == "base64":
            result = base_encodings.encode_base64(text) if action == "encode" else base_encodings.decode_base64(text)
        elif algo == "base91":
            result = base_encodings.encode_base91(text) if action == "encode" else base_encodings.decode_base91(text)
        elif algo == "base122":
            result = base_encodings.encode_base122(text) if action == "encode" else base_encodings.decode_base122(text)
        elif algo == "base2048":
            result = base_encodings.encode_base2048(text) if action == "encode" else base_encodings.decode_base2048(text)
        elif algo == "url":
            result = base_encodings.url_encode(text) if action == "encode" else base_encodings.url_decode(text)
        elif algo == "hex":
            result = base_encodings.encode_hex(text) if action == "encode" else base_encodings.decode_hex(text)
        elif algo == "binary":
            result = ascii_binary.encode_to_binary(text) if action == "encode" else ascii_binary.decode_from_binary(text)

        elif algo == "reverse":
            result = text[::-1]
        elif algo == "rot13":
            result = classic_ciphers.rot13(text)
        elif algo == "ascii":
            result = ascii_binary.encode_to_ascii(text) if action == "encode" else ascii_binary.decode_from_ascii(text)
        elif algo == "leet":
            result = leetspeak.encode_leetspeak(text)
        elif algo == "morse":
            result = morse.encode_morse(text) if action == "encode" else morse.decode_morse(text)

        elif algo == "caesar":
            result = classic_ciphers.caesar_encrypt(text, int(key)) if action == "encode" else classic_ciphers.caesar_decrypt(text, int(key))
        elif algo == "vigenere":
            result = classic_ciphers.vigenere_encrypt(text, key) if action == "encode" else classic_ciphers.vigenere_decrypt(text, key)
        elif algo == "playfair":
            result = classic_ciphers.playfair_encrypt(text, key) if action == "encode" else classic_ciphers.playfair_decrypt(text, key)
        elif algo == "hill":
            result = classic_ciphers.hill_encrypt(text, key) if action == "encode" else classic_ciphers.hill_decrypt(text, key)
        elif algo == "railfence":
            result = classic_ciphers.rail_fence_encrypt(text, key) if action == "encode" else classic_ciphers.rail_fence_decrypt(text, key)
        elif algo == "baconian":
            result = classic_ciphers.baconian_encrypt(text) if action == "encode" else classic_ciphers.baconian_decrypt(text)
        elif algo == "otp":
            result = classic_ciphers.otp_encrypt(text, key) if action == "encode" else classic_ciphers.otp_decrypt(text, key)
        elif algo == "zigzag":
            result = classic_ciphers.zigzag_encrypt(text, int(key)) if action == "encode" else classic_ciphers.zigzag_decrypt(text, int(key))
        elif algo == "a1z26":
            result = classic_ciphers.a1z26_encode_standard(text) if action == "encode" else classic_ciphers.a1z26_decode_standard(text)
        elif algo == "a1z26_advanced":
            sep = key if key else "-"
            result = classic_ciphers.a1z26_encode_advanced(text, sep) if action == "encode" else classic_ciphers.a1z26_decode_advanced(text, sep)

        elif algo == "md5":
            result = hashers.hash_md5(text)
        elif algo == "sha1":
            result = hashers.hash_sha1(text)
        elif algo == "sha224":
            result = hashers.hash_sha224(text)
        elif algo == "sha256":
            result = hashers.hash_sha256(text)
        elif algo == "sha384":
            result = hashers.hash_sha384(text)
        elif algo == "sha512":
            result = hashers.hash_sha512(text)
        elif algo == "sha3_256":
            result = hashers.hash_sha3_256(text)
        elif algo == "ripemd160":
            result = hashers.hash_ripemd160(text)
        elif algo == "crc16":
            result = hashers.hash_crc16(text)
        elif algo == "crc32":
            result = hashers.hash_crc32(text)
        elif algo == "hmac":
            result = hashers.hmac_sha256(text, key)
        elif algo == "hkdf":
            result = hkdf.derive_hkdf_key(text, key)

        elif algo == "aes":
            result = aes_module.aes_encrypt(text, key) if action == "encode" else aes_module.aes_decrypt(text, key)

        # elif algo == "rsa":
        #     if action == "encrypt":
        #          if not public_key:
        #              return jsonify({"result": "[RSA Error] Public key is required"})
        #          result = rsa_module.rsa_encrypt(text, public_key)
        #     elif action == "decrypt":
        #         if not private_key:
        #             return jsonify({"result": "[RSA Error] Private key is required"})
        #         result = rsa_module.rsa_decrypt(text, private_key)

        # elif algo == "ecc":
        #     if action == "encrypt":
        #         if not public_key:
        #             return jsonify({"result": "[RSA Error] Public key is required"})
        #         result = ecc_module.ecc_encrypt(text, public_key)
        #     elif action == "decrypt":
        #         if not private_key:
        #             return jsonify({"result": "[RSA Error] Private key is required"})
        #         result = ecc_module.ecc_decrypt(text, private_key)

        # elif algo == "dsa":
        #     if action == "encode":
        #         if not public_key:
        #             return jsonify({"result": "[RSA Error] Public key is required"})
        #         result = dsa_dh_hmac.dsa_sign(text, private_key)
        #     elif action == "decode":
        #         if not private_key:
        #             return jsonify({"result": "[RSA Error] Private key is required"})
        #         result = dsa_dh_hmac.dsa_verify(key, text, public_key)  # text = signature_b64

        elif algo == "dh":
            p, g, a, A = dsa_dh_hmac.generate_dh_shared_secret()
            result = f"Params:\np={p}, g={g}, Private={a}, Public={A}"

        else:
            result = "[Unsupported Algorithm]"
    except Exception as e:
        result = f"[Error] {str(e)}"

    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(debug=True)
