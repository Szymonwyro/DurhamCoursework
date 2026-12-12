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
    
    n = A
    grid = [[0]*n for i in range(n)]        # arbitary initial state for the grid (all 0's)
    row_used = [set() for j in range(n)]    # initialise sets for each row
    col_used = [set() for j in range(n)]    # initialise sets for each column
    results = []

    # recursive approach to move along each position in the gird
    # our base case is where we are at position n x n; all values filled
    def fill(pos):
        if pos == n * n:
            results.append(copy.deepcopy(grid))
            return results
        row = pos // n
        col = pos % n
        for v in range(1, n+1):
            if v not in row_used[row] and v not in col_used[col]:
                grid[row][col] = v
                row_used[row].add(v)
                col_used[col].add(v)
                fill(pos + 1)
                row_used[row].remove(v)
                col_used[col].remove(v)

    fill(0)

    return results