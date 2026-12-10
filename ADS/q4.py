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

def check_miller(A):
    n = len(A)
    target = set(range(1, n+1))
    # consulted claude opus 5.5 medium for this idea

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
    n = len(A)
    grid = [[0] for i in range(n)]          # arbitary initial state for the grid
    row_used = [set() for j in range(n)]    # initialise sets for each row
    col_used = [set() for j in range(n)]    # initialise sets for each column
    results = []
    # recursive approach to move along each position in the gird
    # our base case is where we are at position nxn; all values filled
    def fill(pos):
        if pos == n * n:
            results.append(copy.deepcopy(grid))
            return results
        row = pos // n
        col = pos % n
        for v in range(1, n+1):
            if v not in row_used[row] or v not in col_used[col]:
                grid[row][col] = v
                row_used[row].add(v)
                col_used[col].add(v)
                fill(pos + 1)
                row_used[row].remove(v)
                col_used[col].remove(v)

    


