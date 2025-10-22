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

def crack_password(hash_to_crack, rainbow_table):
    """Find the original password for a given hash using the rainbow table."""
    for password, hash_value in rainbow_table.items():
        if hash_value == hash_to_crack:
            return password
    return None

if __name__ == "__main__":
    # List of common passwords
    common_passwords = [
        "123456", "password", "123456789", "qwerty", "abc123",
        "password1", "12345678", "admin", "letmein", "welcome"
    ]

    # Generate and display the rainbow table
    rainbow_table = generate_rainbow_table(common_passwords)
    display_rainbow_table(rainbow_table)

    # Example: Crack a hash
    hash_to_crack = input("\nEnter the SHA-256 hash to crack: ")
    cracked_password = crack_password(hash_to_crack, rainbow_table)

    if cracked_password:
        print(f"The original password for the hash is: {cracked_password}")
    else:
        print("Password not found in the rainbow table.")

