import hashlib

def hash_password():
    """Prompt the user for a password and output its SHA-256 hash."""
    # Prompt the user for a password
    password = input("Enter your password: ")
    
    # Encode the password to bytes, then hash it using SHA-256
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    
    # Output the resulting hash
    print("SHA-256 Hash:", hashed_password)

# Run the function
if __name__ == "__main__":
    hash_password()
