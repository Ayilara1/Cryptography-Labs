class HashTable:
    def __init__(self, size):
        """Initialize the hash table with a fixed size."""
        self.size = size
        self.table = [None] * size

    def _hash_function(self, key):
        """Simple hash function to compute the index for a given key."""
        return hash(key) % self.size

    def insert(self, key, value):
        """Insert a key-value pair into the hash table."""
        index = self._hash_function(key)

        # Handle collisions using linear probing
        while self.table[index] is not None:
            if self.table[index][0] == key:
                # Update the value if the key already exists
                self.table[index] = (key, value)
                return
            index = (index + 1) % self.size

        # Insert the new key-value pair
        self.table[index] = (key, value)

    def search(self, key):
        """Search for a value by its key in the hash table."""
        index = self._hash_function(key)

        # Traverse the table to find the key
        while self.table[index] is not None:
            if self.table[index][0] == key:
                return self.table[index][1]  # Return the value
            index = (index + 1) % self.size

        return None  # Key not found

    def delete(self, key):
        """Delete a key-value pair from the hash table."""
        index = self._hash_function(key)

        # Traverse the table to find the key
        while self.table[index] is not None:
            if self.table[index][0] == key:
                # Remove the key-value pair
                self.table[index] = None

                # Rehash subsequent keys to fill the gap
                next_index = (index + 1) % self.size
                while self.table[next_index] is not None:
                    rehash_key, rehash_value = self.table[next_index]
                    self.table[next_index] = None
                    self.insert(rehash_key, rehash_value)
                    next_index = (next_index + 1) % self.size

                return
            index = (index + 1) % self.size

        print("Key not found")

# Example usage
if __name__ == "__main__":
    hash_table = HashTable(10)

    # Insert key-value pairs
    hash_table.insert("apple", 1)
    hash_table.insert("banana", 2)
    hash_table.insert("cherry", 3)

    # Search for keys
    print("Search apple:", hash_table.search("apple"))  # Output: 1
    print("Search banana:", hash_table.search("banana"))  # Output: 2

    # Delete a key
    hash_table.delete("banana")
    print("Search banana after deletion:", hash_table.search("banana"))  # Output: None

    # Insert another key
    hash_table.insert("date", 4)
    print("Search date:", hash_table.search("date"))  # Output: 4
