
import hashlib
import argparse
import os


def calculate_hash(file_path):
    """Calculate SHA-256 hash of a file."""

    sha256_hash = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256_hash.update(chunk)

        return sha256_hash.hexdigest()

    except (OSError, PermissionError) as error:
        print(f"[ERROR] {error}")
        return None


def check_integrity(file_path, original_hash):
    """Verify file integrity using SHA-256."""

    current_hash = calculate_hash(file_path)

    if current_hash is None:
        return

    print("\n========== FILE INTEGRITY CHECK ==========")
    print(f"File: {file_path}")
    print(f"Original Hash: {original_hash}")
    print(f"Current Hash:  {current_hash}")

    if current_hash.lower() == original_hash.lower():
        print("\n[+] STATUS: FILE IS INTEGRITY VERIFIED")
    else:
        print("\n[!] STATUS: FILE HAS BEEN MODIFIED")

    print("==========================================")


def main():
    parser = argparse.ArgumentParser(
        description="File Integrity Checker using SHA-256"
    )

    parser.add_argument(
        "file",
        help="Path of the file to check"
    )

    parser.add_argument(
        "--hash",
        help="Original SHA-256 hash for verification"
    )

    args = parser.parse_args()

    if not os.path.isfile(args.file):
        print("[ERROR] File does not exist.")
        return

    if args.hash:
        check_integrity(args.file, args.hash)
    else:
        file_hash = calculate_hash(args.file)

        if file_hash:
            print("\n========== FILE HASH ==========")
            print(f"File: {args.file}")
            print(f"SHA-256: {file_hash}")
            print("===============================")


if __name__ == "__main__":
    main()
