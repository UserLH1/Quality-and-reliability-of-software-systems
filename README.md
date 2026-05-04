# Simple Python File Encryptor & Entropy Analyzer

## Overview
This is a lightweight Python application designed to securely encrypt and decrypt text files. It was specifically developed as a practical project for the "Quality and Reliability of Software Systems" course to demonstrate the V-Model software development lifecycle, focusing on software architecture, traceability, and robustness.

Instead of just encrypting data, the tool includes a Shannon Entropy calculator. This acts as an automated verification method to mathematically prove that the encryption algorithm is doing its job properly by turning predictable text into highly random data.

## Features
* **Secure File Encryption:** Uses AES-128 in CBC mode.
* **Data Integrity:** Implements HMAC with SHA256 to ensure the encrypted files are not corrupted or tampered with.
* **Key Management:** Automatically generates and safely loads encryption keys.
* **Automated Verification (Entropy):** Calculates the Shannon Entropy of files (measuring randomness from 0.0 to 8.0) to verify the strength of the encryption.
* **Robust Error Handling:** Built-in safeguards prevent the application from crashing when facing missing files, incorrect keys, or corrupted data.

## Architecture and Design Decisions
To minimize the risk of human error and security vulnerabilities, this project uses the `Fernet` module from Python's standard `cryptography` library. 

Rather than manually implementing Advanced Encryption Standard (AES) — which requires careful handling of Initialization Vectors (IV) and block padding — Fernet serves as a secure wrapper. It handles the low-level AES mechanics, padding, and HMAC authentication automatically. This modular design ensures the codebase remains clean, testable, and highly maintainable.

## V-Cycle Implementation Notes
For the evaluation assignment, this application covers several key aspects of the V-Model:
* **Requirements to Components:** The code is strictly separated into functional modules (Key Management, Encryption, Decryption, Analysis).
* **Verification:** The entropy calculator serves as an automated test to verify that the encryption requirement is met (encrypted files should have an entropy score close to 8.0).
* **Robustness:** Demonstrated through `try-except` blocks that catch and manage file and cryptographic exceptions gracefully, improving the overall reliability of the software.

## Installation

1. Ensure you have Python 3 installed on your system.
2. Install the required cryptography library by running the following command in your terminal:

    ```bash
    pip install cryptography
    ```

## How to Use

Simply run the main script from your terminal:

    ```bash
    python main.py
    ```

**Standard Workflow:**
1. The script creates a dummy text file named `mesaj_secret.txt`.
2. It generates a unique cryptographic key (`secret.key`) and saves it locally.
3. The encryption module reads the dummy file and outputs a secure `mesaj_secret.txt.enc` file.
4. The decryption module reads the `.enc` file, applies the key, and restores the original content to `mesaj_secret_recuperat.txt`.

*Note: You can easily modify the main block of the script to pass your own file paths to the encryption and decryption functions.*