# Cryptography and Blockchain Fundamentals

A menu-driven Python console application demonstrating SHA-256 hashing, RSA digital signatures, public-private key generation, signature verification, and an in-memory vehicle registration system.

## Project Overview

The Cryptography and Blockchain Fundamentals application demonstrates the basic concepts of cryptography and secure data management using Python.

The application allows users to generate SHA-256 hashes, create digital signatures using RSA private keys, verify signatures using public keys, and register and retrieve vehicle information through a simple menu-driven interface.

## Features

- Menu-driven console application
- SHA-256 hash generation
- RSA 2048-bit public-private key generation
- RSA-PSS digital signature creation
- Digital signature verification
- Valid and invalid signature detection
- Base64 signature encoding
- Vehicle registration
- Vehicle details retrieval
- Duplicate number plate prevention
- Empty input validation
- Invalid menu choice handling
- Error handling

## Requirements

- Python 3.9 or newer
- pip Package Manager
- Cryptography Python Library
- VS Code or any Python IDE

## Project Structure

```text
cryptography- Assignment-2/
│
├── Assignment 2 Screenshot/
│   ├── Screenshot 2026-12-18 124911.png
│   ├── Screenshot 2026-12-18 124943.png
│   ├── Screenshot 2026-12-18 125008.png
│   ├── Screenshot 2026-12-18 125143.png
│   ├── Screenshot 2026-12-18 125232.png
│   ├── Screenshot 2026-12-18 170302.png
│   ├── Screenshot 2026-12-18 170454.png
│   ├── Screenshot 2026-12-18 170552.png
│   └── Screenshot 2026-12-18 170606.png
│
├── main.py
├── requirements.txt
├── test_main.py
└── README.md
```

## Installation

Open the project folder in VS Code and install the required Python dependencies using the following command:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Execute the following command in the terminal:

```bash
python main.py
```

The application automatically generates an RSA public-private key pair for the current session.

## Application Menu

```text
=== CRYPTOGRAPHY AND BLOCKCHAIN FUNDAMENTALS ===

1. Generate SHA-256 Hash
2. Create Digital Signature
3. Verify Digital Signature
4. Register Vehicle
5. Retrieve Vehicle
6. Exit

Enter your choice:
```

The application continuously displays the menu until the user selects the Exit option.

## System Functionality

### SHA-256 Hashing

The application accepts a text message from the user and converts it into a fixed-length 256-bit hash using Python's hashlib library.

The generated hash is displayed as a 64-character hexadecimal string.

### RSA Digital Signature

The application generates a 2048-bit RSA public-private key pair.

- The private key is used to create digital signatures.
- The public key is used to verify digital signatures.
- RSA-PSS padding and SHA-256 are used for signing and verification.
- The generated signature is displayed in Base64 format.

### Vehicle Registration System

The vehicle registration system allows users to store and retrieve vehicle details using a unique number plate.

Each vehicle record contains:

- Number Plate
- Owner Name
- Vehicle Model

The system prevents duplicate number plates and displays an appropriate error message when a vehicle is not found.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| hashlib | SHA-256 hash generation |
| RSA | Public-private key cryptography |
| RSA-PSS | Digital signature padding |
| Cryptography | Key generation, signing and verification |
| Base64 | Digital signature encoding |
| Dictionary | In-memory vehicle data storage |
| unittest | Automated testing |
| GitHub | Source code management |
| VS Code | Development environment |

---

## Output Screenshots

The following screenshots demonstrate the actual execution of all menu options and validation features of the Cryptography and Blockchain Fundamentals application.

### 1. Main Menu and RSA Key Generation

The application successfully generates an RSA public-private key pair for the current session and displays six menu options for cryptographic operations and vehicle registration.

**Output:** RSA public-private key pair generated for this session.

![Main Menu](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20124911.png)

[View Full Screenshot](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20124911.png)

---

### 2. SHA-256 Hash Generation

The system accepts a text message and generates its SHA-256 hash using Python's hashlib library.

**Input Message:** Hello...

**Generated SHA-256 Hash:**

```text
d53d202d5a6b09896bc9075c6e8531a176aac88800c1fba8bf45af1654e22270
```

This demonstrates the conversion of a text message into a fixed-length cryptographic hash.

![SHA-256 Hash Generation](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20124943.png)

[View Full Screenshot](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20124943.png)

---

### 3. Digital Signature Generation

The application generates a digital signature using the RSA private key.

**Input Message:** Blockchain Assignment 2

**Output:** Digital signature generated in Base64 format.

The generated signature can be copied and used for verification through menu option 3 during the same session.

![Digital Signature Generation](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20125008.png)

[View Full Screenshot](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20125008.png)

---

### 4. Valid Digital Signature Verification

The original message and its corresponding digital signature are verified using the RSA public key.

**Input Message:** Blockchain Assignment 2

**Signature:** Original generated Base64 signature.

**Output:** Signature is valid.

This demonstrates successful verification of the original message using its corresponding digital signature.

![Valid Digital Signature](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20125143.png)

[View Full Screenshot](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20125143.png)

---

### 5. Invalid Digital Signature Verification

The original message is modified while using the same digital signature.

**Original Message:** Blockchain Assignment 2

**Modified Message:** Blockchain Assignment

**Signature:** Original generated Base64 signature.

**Output:** Signature is invalid.

The application successfully detects that the original message has been modified and rejects the signature verification.

This demonstrates message integrity and tampering detection.

![Invalid Digital Signature](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20125232.png)

[View Full Screenshot](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20125232.png)

---

### 6. Vehicle Registration

The application successfully registers a vehicle with the following details:

| Field | Details |
|---|---|
| Number Plate | GJ09SD1108 |
| Owner Name | DEEP |
| Vehicle Model | LAND ROVER DEFENDER |

**Output:** Vehicle registered successfully.

The vehicle details are stored in the in-memory vehicle registration system.

![Vehicle Registration](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20170302.png)

[View Full Screenshot](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20170302.png)

---

### 7. Vehicle Retrieval

The application retrieves the registered vehicle details using its unique number plate.

**Input Number Plate:** GJ09SD1108

**Retrieved Vehicle Details:**

| Field | Details |
|---|---|
| Number Plate | GJ09SD1108 |
| Owner Name | DEEP |
| Vehicle Model | LAND ROVER DEFENDER |

The system successfully displays the correct vehicle information associated with the entered number plate.

![Vehicle Retrieval](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20170454.png)

[View Full Screenshot](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20170454.png)

---

### 8. Duplicate Number Plate Prevention

The application prevents duplicate vehicle registration when an existing number plate is entered again with different owner and model details.

**Duplicate Registration Attempt:**

| Field | Details |
|---|---|
| Number Plate | GJ09SD1108 |
| Owner Name | MEET |
| Vehicle Model | BMW X8 |

**Output:** Error: Number plate already registered.

This demonstrates successful duplicate number plate validation and prevents an existing vehicle record from being overwritten.

![Duplicate Number Plate Prevention](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20170552.png)

[View Full Screenshot](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20170552.png)

---

### 9. Exit Program

The application exits successfully when the user selects option 6.

**Selected Option:** 6

**Output:** Goodbye!

This demonstrates the successful termination of the menu-driven application.

![Exit Program](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20170606.png)

[View Full Screenshot](./Assignment%202%20Screenshot/Screenshot%202026-12-18%20170606.png)

---

## Input Validation

The application implements the following input validation mechanisms:

- Rejects duplicate vehicle number plates.
- Normalizes number plates by ignoring case, spaces, and hyphens.
- Rejects empty vehicle registration fields.
- Handles invalid menu choices.
- Detects invalid digital signatures.
- Rejects verification when the original message has been modified.
- Displays an error when a requested vehicle is not registered.

## Testing

Automated tests are provided in the test_main.py file.

Run the tests using the following command:

```bash
python -m unittest -v
```

The main testing scenarios include:

- SHA-256 hash generation
- RSA digital signature generation
- Valid digital signature verification
- Invalid digital signature verification
- Vehicle registration
- Vehicle retrieval
- Duplicate number plate validation
- Input validation

## Execution Results

The following results are based on the demonstrated application output screenshots.

| No. | Feature | Status |
|---|---|---|
| 1 | Menu-Driven Application | Passed |
| 2 | SHA-256 Hash Generation | Passed |
| 3 | RSA Public-Private Key Generation | Passed |
| 4 | Digital Signature Generation | Passed |
| 5 | Valid Signature Verification | Passed |
| 6 | Invalid Signature Detection | Passed |
| 7 | Vehicle Registration | Passed |
| 8 | Vehicle Retrieval | Passed |
| 9 | Duplicate Number Plate Prevention | Passed |
| 10 | Exit Program | Passed |

## Limitations

This project is an educational prototype designed to demonstrate cryptography and blockchain fundamentals.

- Vehicle records are stored in memory.
- Vehicle records are cleared when the application exits.
- RSA keys are generated for each new session.
- Signatures created in a previous session cannot be verified using a newly generated key pair.
- The application does not use a permanent database.
- The application does not implement a distributed blockchain.
- The vehicle registration system is not intended for production use.

## Future Enhancements

- Database integration for permanent vehicle record storage.
- Secure RSA key storage and management.
- Import and export of public and private keys.
- Graphical user interface for easier interaction.
- User authentication and access control.
- Blockchain-based vehicle registration records.
- Vehicle ownership transfer management.
- Digital certificate integration.
- Transaction history and audit logging.

## Learning Outcomes

This project provides practical knowledge of:

- Cryptographic hash functions
- SHA-256 hashing
- Asymmetric cryptography
- RSA public-private key generation
- Digital signature creation and verification
- Message integrity and tampering detection
- Base64 encoding
- Python dictionary-based data management
- Input validation and error handling
- Menu-driven application development

## Conclusion

The Cryptography and Blockchain Fundamentals application successfully demonstrates SHA-256 hashing, RSA public-private key generation, digital signature creation and verification, and vehicle registration through a menu-driven Python console application.

The system correctly verifies valid digital signatures, detects invalid signatures, registers and retrieves vehicle details, and prevents duplicate vehicle registrations.

All six menu options have been executed successfully, and the nine output screenshots demonstrate the working functionality of the application.

This project provides a practical understanding of cryptographic fundamentals, digital signatures, message integrity, and vehicle data management using Python.

---

**Assignment 2: Cryptography and Blockchain Fundamentals**
