from q3_supplementary import HashTable

def hash_linear(d):
    """Inserts/deletes keys from the list d into a hash table
    and returns the HashTable which contains the state of the 
    hash table after these insertions. Positive values in d
    are insertions, negative values deletions.

    Use just one HashTable instance inside this function.
    
    Uses linear probing to resolve collisions.

    Replaces deleted values by Tombstones (None)
    """
    # hash function: h(k) = 7k + 11 mod(23)

    lin_hash_table = HashTable(23)
    
    for key in d:
        if key < 0:
            # find match, remove it and put a tombstone
            start = ((7 * (-key)) + 11) % 23
            for i in range(23):
                index = (start + i) % 23
                if lin_hash_table.lookup(index) == -key:
                    lin_hash_table.store(index, None)
                    break
        else:
            start = ((7 * key) + 11) % 23
            for i in range(23):
                index = (start + i) % 23
                if lin_hash_table.lookup(index) in ('-', None):
                    lin_hash_table.store(index, key)
                    break

def hash_quadratic(d):
    """Inserts/deletes keys from the list d into a hash table
    and returns the HashTable which contains the state of the 
    hash table after these insertions. Positive values in d
    are insertions, negative values deletions.

    Use just one HashTable instance inside this function.
    
    Uses quadratic probing to resolve collisions.

    Replaces deleted values by Tombstones (None)
    """
    quad_hash_table = HashTable(23)
    for key in d:
        if key < 0:
            # find match, remove it and put a tombstone
            start = ((7 * (-key)) + 11) % 23
            for i in range(23):
                index = (start + i*i) % 23
                if quad_hash_table.lookup(index) == -key:
                    quad_hash_table.store(index, None)
                    break
        else:
            start = ((7 * key) + 11) % 23
            for i in range(23):
                index = (start + i*i) % 23
                if quad_hash_table.lookup(index) in ('-', None):
                    quad_hash_table.store(index, key)
                    break