from cryptography.fernet import Fernet
import hashlib
import json

# Load encryption key
def load_key():
    return open("key.key", "rb").read()

key = load_key()
cipher = Fernet(key)

# Verify hash of file
def verify_hash(filename, original_hash):
    with open(filename, "rb") as file:
        data = file.read()
    return hashlib.sha256(data).hexdigest() == original_hash

# Decrypt file
def decrypt_file(enc_filename):
    # Load metadata
    with open("metadata.json", "r") as meta_file:
        metadata_list = json.load(meta_file)

# Find metadata for this file
    metadata = None
    for m in metadata_list:
        if m["encrypted_filename"] == enc_filename:
            metadata = m
            break

    if metadata is None:
        print("Metadata not found for this file!")
        return

# Decrypt
    with open(enc_filename, "rb") as enc_file:
        encrypted_data = enc_file.read()

    decrypted_data = cipher.decrypt(encrypted_data)
    original_filename = metadata["original_filename"]

    with open("decrypted_" + original_filename, "wb") as dec_file:
        dec_file.write(decrypted_data)

# Verify hash
    if verify_hash("decrypted_" + original_filename, metadata["hash"]):
        print(f"{original_filename} decrypted successfully and verified")
    else:
        print(f"Warning: {original_filename} hash mismatch! File may be tampered")

# Run decryption
decrypt_file("test.txt.enc")
input("Press Enter to exit")