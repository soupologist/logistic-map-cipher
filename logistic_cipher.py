import numpy as np
import math

def generate_keystream(r, x0, n_bytes, discard=200):
    # r -> the control parameter of the logistic map, typically 0 < r <= 4
    # x0 -> the initial value or the starting point for iteration, should be b/w 0 and 1 exclusive
    # n_bytes -> the output sequence length
    # discard -> how many initial iterations to skip, default=200

    x = float(x0)
    keystreamValues = np.empty(n_bytes, dtype=np.uint8)

    for _ in range(discard):
        x = r * x * (1 - x)
    
    for i in range(n_bytes):
        x = r * x * (1 - x)
        val = int(x * 256) % 256
        keystreamValues[i] = val

    return keystreamValues

# ks = generate_keystream(r=4, x0=0.345, n_bytes=10)
# print(ks)

def xor_bytes(data_bytes: bytes, keystreamValues) -> bytes:
    data = np.frombuffer(data_bytes, dtype=np.uint8)
    return bytes(np.bitwise_xor(data, keystreamValues[:len(data)]).tolist())

def encrypt(plaintext: str, r: float, x0: float):
    ks = generate_keystream(r, x0, len(plaintext))
    return xor_bytes(plaintext.encode(), ks), ks

def decrypt(ciphertext: bytes, r: float, x0: float) -> str:
    ks = generate_keystream(r, x0, len(ciphertext))
    return xor_bytes(ciphertext, ks).decode(errors="ignore")

def shannon_entropy(byte_arr) -> float:
    # computes Shannon Entropy of the byte array, a measure of randomness

    vals, counts = np.unique(byte_arr, return_counts=True)
    probs = counts / counts.sum()
    return float(-np.sum(probs * np.log2(probs)))
