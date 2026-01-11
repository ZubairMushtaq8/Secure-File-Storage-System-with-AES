# Secure-File-Storage-System-with-AES
The Secure File Storage System is a Python-based application that allows users to securely store and retrieve files using AES-256 encryption.
It ensures confidentiality, integrity, and secure access to files stored locally.
This project demonstrates core cryptography concepts and secure file-handling practices used in real-world cybersecurity systems.

Objectives

Encrypt files securely using AES-256
Prevent unauthorized access to sensitive data
Verify file integrity to detect tampering
Safely decrypt files when authorized

🛠️ Tools & Technologies

Python 3
cryptography library (Fernet / AES)
hashlib (SHA-256 for integrity)
CLI-based interface (GUI optional with PyQt5)

📂 Project Structure
secure_file_storage/
│
├── encrypt.py        # Encrypts files using AES-256
├── decrypt.py        # Decrypts encrypted files
├── key.key           # Securely stored encryption key
├── metadata.json     # Stores file metadata (hash, timestamp)
└── README.md

⚙️ Features

🔑 AES-256 Encryption for strong data protection
📁 Encrypts files and saves them with .enc extension
🕒 Stores metadata (original filename, timestamp, hash)
🔍 SHA-256 hash verification to ensure file integrity
🔓 Secure file decryption with key validation

🚀 How It Works (Step-by-Step)
1️⃣ Generate Encryption Key

A secure AES key is generated and stored in key.key
Key is reused for encryption and decryption

2️⃣ File Encryption

User selects a file
File content is encrypted using AES-256
Encrypted file is saved as filename.enc

3️⃣ Metadata Storage

Original filename
Encryption timestamp
SHA-256 hash of original file
Stored securely in metadata.json

4️⃣ File Decryption

Encrypted file is decrypted using the same key
Hash is recalculated and verified
File is restored only if integrity check passes

▶️ How to Run the Project
🔹 Install Dependencies
pip install cryptography

🔹 Encrypt a File
python encrypt.py

🔹 Decrypt a File
python decrypt.py

🔐 Security Highlights

Uses industry-standard AES-256 encryption
Prevents file tampering using hash verification
Ensures confidentiality and integrity of stored files
Demonstrates secure key management practices

📘 Use Cases

Secure personal document storage
Encrypted backups
Learning cryptography fundamentals
Academic and cybersecurity projects

⚠️ Disclaimer

This project is developed for educational purposes only.
For production systems, advanced key management and secure storage mechanisms are recommended.

👨‍💻 Author

Zubair Mushtaq
Cyber Security Engineer
M.Tech in Cyber Security
