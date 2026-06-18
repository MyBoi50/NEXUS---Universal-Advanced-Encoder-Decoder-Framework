const BACKEND_URL = "http://127.0.0.1:5000/api/process";

// Main function to encode/decode using selected algorithm
async function run(action) {
    const inputText = document.getElementById("inputText").value;
    const key = document.getElementById("keyInput").value;
    const publicKey = document.getElementById("publicKeyInput").value;
    const privateKey = document.getElementById("privateKeyInput").value;

    const algo = action === "encode"
        ? document.getElementById("encodeAlgorithm").value
        : document.getElementById("decodeAlgorithm").value;

    const payload = {
        algorithm: algo,
        action: action,
        text: inputText,
        key: key,
        public_key: publicKey,
        private_key: privateKey
    };

    const res = await fetch(BACKEND_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
    });

    const data = await res.json();
    document.getElementById("output").innerText = `${algo.toUpperCase()}:\n${data.result}`;
}

// Try All encoders or decoders
async function tryAll(action) {
    const inputText = document.getElementById("inputText").value;
    const key = document.getElementById("keyInput").value;
    const publicKey = document.getElementById("publicKeyInput").value;
    const privateKey = document.getElementById("privateKeyInput").value;

    const algorithmList = getAlgorithms(action);

    let output = `🔁 Try All (${action.toUpperCase()}):\n\n`;

    for (let algo of algorithmList) {
        const payload = {
            algorithm: algo,
            action: action,
            text: inputText,
            key: key,
            public_key: publicKey,
            private_key: privateKey
        };

        try {
            const res = await fetch(BACKEND_URL, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            const data = await res.json();
            output += `${algo.toUpperCase()}:\n${data.result}\n\n`;
        } catch (err) {
            output += `${algo.toUpperCase()}:\n[Error calling backend]\n\n`;
        }
    }

    document.getElementById("output").innerText = output;
}

// List of supported algorithms for each mode
function getAlgorithms(action) {
    if (action === "encode") {
        return [
            "base16", "base32", "base58", "base64", "base91","base122","base2048",
            "url", "hex", "binary",
            "reverse", "rot13", "ascii", "leet", "morse",
            "caesar", "vigenere","playfair","hill","railfence","baconian","otp","zigzag","a1z26","a1z26_advanced", "md5", "sha1", "sha224",
            "sha256", "sha384", "sha512", "sha3_256",
            "ripemd160", "crc16", "crc32", "hmac", "hkdf",
            "aes", "dh"
        ];
    } else {
        return [
            "base16", "base32", "base58", "base64", "base91","base122","base2048",
            "url", "hex", "binary",
            "reverse", "rot13", "ascii", "leet", "morse",
            "caesar", "vigenere","playfair","hill","railfence","baconian","otp","zigzag","a1z26","a1z26_advanced", "aes", "hmac", "hkdf"
        ];
    }
}
