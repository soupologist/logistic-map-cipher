import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from logistic_cipher import (
    encrypt, decrypt, shannon_entropy,

)

st.set_page_config(page_title="Logistic Cipher Demo", layout="centered")

st.title("Chaotic Encryption w/ Logistic Map")
st.write("Explore how the logistic map xn+1 = r·xn·(1−xn) can be used for a simple stream cipher.")

# --- Inputs ---
plaintext = st.text_area("Enter plaintext:", "Hello chaos world!")
r = st.slider("Parameter r", 2.5, 4.0, 3.99, 0.0001)
x0 = st.number_input("Initial value x₀ (0 < x₀ < 1)", value=0.3456789, min_value=0.0, max_value=1.0)

col1, col2 = st.columns(2)
with col1:
    if st.button("Encrypt"):
        ciphertext, ks = encrypt(plaintext, r, x0)
        st.session_state["ciphertext"] = ciphertext
        st.session_state["keystream"] = ks

        st.write("**Ciphertext (hex):**")
        st.code(ciphertext.hex())

with col2:
    if st.button("Decrypt"):
        if "ciphertext" in st.session_state:
            decrypted = decrypt(st.session_state["ciphertext"], r, x0)
            st.write("**Decrypted text:**")
            st.code(decrypted)
        else:
            st.warning("Encrypt something first!")

# -------------------------------------------------------
# --- Keystream Analysis ---
# -------------------------------------------------------
if "keystream" in st.session_state:

    ks = st.session_state["keystream"]

    st.subheader("Keystream statistics")
    entropy = shannon_entropy(ks)

    st.write(f"Shannon entropy: **{entropy:.4f} bits/byte**")
    st.write(f"Mean: {np.mean(ks):.2f}, Std: {np.std(ks):.2f}")

    # Histogram
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.hist(ks, bins=256, range=(0, 256))
    ax.set_title(f"Keystream distribution (r={r})")
    ax.set_xlabel("Byte value (0–255)")
    ax.set_ylabel("Count")
    st.pyplot(fig)