import hashlib

def generate_rainbow_table(passwords):
    """Generate a rainbow table for a list of passwords with their SHA-256 hashes."""
    rainbow_table = {}
    for password in passwords:
        # Compute the SHA-256 hash of the password
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        rainbow_table[password] = hashed_password
    return rainbow_table

def display_rainbow_table(rainbow_table):
    """Display the rainbow table in a readable format."""
    print("Password\t\tSHA-256 Hash")
    print("-------------------------------------------")
    for password, hash_value in rainbow_table.items():
        print(f"{password}\t\t{hash_value}")

if __name__ == "__main__":
    # List of common passwords
    common_passwords = [
        "123456", "password", "123456789", "qwerty", "abc123",
        "password1", "12345678", "admin", "letmein", "welcome"
    ]

    # Generate and display the rainbow table
    rainbow_table = generate_rainbow_table(common_passwords)
    display_rainbow_table(rainbow_table)
