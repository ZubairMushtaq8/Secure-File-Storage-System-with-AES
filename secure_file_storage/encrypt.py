from cryptography.fernet import Fernet
import hashlib
import json
from datetime import datetime

# Load encryption key
def load_key():
    return open("key.key", "rb").read()

key = load_key()
cipher = Fernet(key)

# Compute SHA-256 hash of file
def get_file_hash(filename):
    with open(filename, "rb") as file:
        file_data = file.read()
    return hashlib.sha256(file_data).hexdigest()

# Encrypt file
def encrypt_file(filename):
    with open(filename, "rb") as file:
        file_data = file.read()

    encrypted_data = cipher.encrypt(file_data)

    enc_filename = filename + ".enc"
    with open(enc_filename, "wb") as enc_file:
        enc_file.write(encrypted_data)
# Prepare metadata
    metadata = {
        "original_filename": filename,
        "encrypted_filename": enc_filename,
        "hash": get_file_hash(filename),
        "timestamp": str(datetime.now())
    }

    # Save metadata
    try:
        with open("metadata.json", "r") as meta_file:
            data = json.load(meta_file)
    except FileNotFoundError:
        data = []

    data.append(metadata)

    with open("metadata.json", "w") as meta_file:
        json.dump(data, meta_file, indent=4)

    print(f"{filename} encrypted successfully with metadata recorded")

# Run encryption
encrypt_file("test.txt")
input("Press Enter to exit")