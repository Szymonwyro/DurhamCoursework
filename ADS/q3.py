from q3_supplementary import HashTable

def hash_linear(d):

    # hash function: h(k) = 7k + 11 mod(23)

    lin_hashtable = HashTable(23)
    
    for key in d:
        if key < 0:
            # find match, remove it and put a tombstone
            start = ((7 * (-key)) + 11) % 23
            for i in range(23):
                index = (start + i) % 23
                if lin_hashtable.lookup(index) == -key:
                    lin_hashtable.store(index, None)
                    break
        else:
            start = ((7 * key) + 11) % 23
            for i in range(23):
                index = (start + i) % 23
                if lin_hashtable.lookup(index) in ('-', None):
                    lin_hashtable.store(index, key)
                    break

    return lin_hashtable

def hash_quadratic(d):

    quad_hashtable = HashTable(23)
    for key in d:
        if key < 0:
            # find match, remove it and put a tombstone
            start = ((7 * (-key)) + 11) % 23
            for i in range(23):
                index = (start + i*i) % 23
                if quad_hashtable.lookup(index) == -key:
                    quad_hashtable.store(index, None)
                    break
        else:
            start = ((7 * key) + 11) % 23
            for i in range(23):
                index = (start + i*i) % 23
                if quad_hashtable.lookup(index) in ('-', None):
                    quad_hashtable.store(index, key)
                    break

    return quad_hashtable