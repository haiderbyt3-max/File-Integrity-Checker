# File Integrity Checker

A Python-based File Integrity Checker that uses the SHA-256 cryptographic hashing algorithm to calculate and verify file hashes.

This tool helps identify whether a file has been modified by comparing its current hash with an original hash. It is designed as a practical cybersecurity project to demonstrate file integrity verification and cryptographic hashing concepts.

## Features

- Generate SHA-256 file hashes.
- Verify file integrity.
- Detect file modifications.
- Read files in chunks for memory efficiency.
- Handle missing files and file access errors.
- Simple command-line interface.
- Built using Python's standard library.

## Technologies Used

- Python 3
- hashlib
- argparse
- os

## Project Structure

```text
File-Integrity-Checker/
│
├── file_integrity_checker.py
├── README.md
├── .gitignore
├── requirements.txt
└── LICENSE
```

## Installation

**1. Clone the repository**

```bash
https://github.com/haiderbyt3-max/File-Integrity-Checker
```

**2. Navigate to the project directory**

```bash
cd File-Integrity-Checker
```

**3. Run the program**

No external Python packages are required.

## Usage

**Generate a SHA-256 hash**

```bash
python file_integrity_checker.py example.txt
```

**Verify file integrity**

```bash
python file_integrity_checker.py example.txt --hash YOUR_ORIGINAL_SHA256_HASH
```

## How It Works

1. The program reads the selected file.
2. SHA-256 generates a unique hash based on its contents.
3. The generated hash can be saved as an original reference.
4. During verification, a new hash is calculated.
5. Both hashes are compared to identify possible modifications.

## Cybersecurity Concepts

- Cryptographic Hashing
- SHA-256 Algorithm
- File Integrity Verification
- Data Integrity
- Python File Handling

## Learning Objectives

This project demonstrates practical implementation of cryptographic hashing and file integrity verification using Python.

## Disclaimer

This project is developed for educational purposes and authorized cybersecurity learning.

## Author

**Haider Ali**

Python Developer | Ethical Cybersecurity Learner

GitHub: https://github.com/haiderbyt3-max

