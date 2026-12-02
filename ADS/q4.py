#Let us call a two-dimensional n ×n array A a Miller array of size n if (a) every element in the
#array A[i][j] is drawn from the set of integers C = {1, 2, ..., n}, (b) each row is a permutation
#of C, and (c) each column is a permutation of C. In other words, the Miller array is filled
#using n sets of n integers in such a way that no row or column contains the same integer
#twice.
#Concretely, here is an example of a Miller array A of size 4:
#A =
#4 3 2 1
#3 2 1 4
#2 1 4 3
#1 4 3 2

import copy

# use deepcopy to modify a copy without changing A

# function check_miller(A) returns True if an array is indeed a Miller array

def check_miller(A):
    n = len(A)
    target = set(range(1, n+1))

    for i in range(n):
        if len(A[i]) != n or set(A[i]) != target:
            return False
    for j in range(n):
        column_values = [A[i][j] for i in range(n)]
        column_set = set(column_values)
        if column_set != target:
            return False

    return True

def all_miller(A):
    pass
