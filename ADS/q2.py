from q2_supplementary import Node, LinkedGrid

def fetch(linked_grid, i, j):
    """Returns the data at position (i, j) in the linked grid; i.e. the data held in the ith row and the jth column.
    Note: i and j are 1-indexed. fetch(linked_grid, 1, 1) returns the data in the head node.
    """
    i_value = linked_grid.head

    for i in range(i -1):
        i_value = i_value.nextY

    j_value = i_value

    for j in range(j-1):
        j_value = j_value.nextX
    
    return j_value.data

def equal_values(linked_grid_a, linked_grid_b):

    if linked_grid_a.sizeX != linked_grid_b.sizeX:
        return False
    if linked_grid_a.sizeY != linked_grid_b.sizeY:
        return False
    # from here onwards we know they are the same size

    row_a = linked_grid_a.head
    row_b = linked_grid_b.head
    while row_a is not None:
        node_a = row_a
        node_b = row_b
        while node_a is not None:
            if node_a != node_b:
                return False
            node_a = node_a.nextX
            node_b = node_b.nextX
        row_a = row_a.nextY
        row_b = row_b.nextY

    return True

def extract_row(linked_grid,i):     
    """Removes row i from the input linked grid and
    returns a new linked grid consisting of that row i
    """
    if i == 1:
        extracted_start = linked_grid.head          # for top row, the start of the extracted row is going to be the start of the original   
        linked_grid.head = extracted_start.nextY    # for top row, the rest of the grid will start at the node below the original head
        new_node = extracted_start                  # new node iterates through the extracted row, removing its links to the original grid

        while new_node is not None:
            new_node.nextY = None
            new_node = new_node.nextX
    else:
        # we need to take the row above the extracted one, and have its nextY's skip over the extracted row.
        above = linked_grid.head
        below = above.nextY.nextY
        for j in range(i - 2):
            above = above.nextY
            below = below.nextY

        extracted_start = above.nextY
        node = extracted_start
        while node is not None:
            node.nextY = None
            node = node.nextX

        while above is not None:
            above.nextY = below
            above = above.nextX
            if below is not None:
                below = below.nextX

    linked_grid.sizeY -= 1
    return LinkedGrid(extracted_start, linked_grid.sizeX, 1)         

def extract_column(linked_grid,j):
    if j == 1:
        extracted_start = linked_grid.head
        linked_grid.head = linked_grid.head.nextX
        new_node = extracted_start
        while new_node is not None:
            new_node.nextX = None
            new_node = new_node.nextY
    else:
        # we need to take the nodes in the column to the left of the extracted one and connect them to the one to its right
        left = linked_grid.head
        right = left.nextX.nextX
        for i in range(j-2):
            left = left.nextX
            right = right.nextX

        extracted_start = left.nextX
        node = extracted_start
        while node is not None:
            node.nextX = None
            node = node.nextY

        while left is not None:
            left.nextX = right
            left = left.nextY
            if right is not None:
                right = right.nextY

    linked_grid.sizeX -= 1
    return LinkedGrid(extracted_start, 1, linked_grid.sizeY)
    
def transpose(linked_grid):
    row = linked_grid.head
    while row is not None:
        next_row = row.nextY
        node = row
        while node is not None:
            next_node = node.nextX
            temp = node.nextX
            node.nextX = node.nextY
            node.nextY = temp
            node = next_node
        row = next_row
    tempSize = linked_grid.sizeX
    linked_grid.sizeX = linked_grid.sizeY
    linked_grid.sizeY = tempSize

    return linked_grid


def element_wise_multiply(linked_grid_a, linked_grid_b):
    """Returns a linked grid which is the element-wise product of the two input linked grids.
    Assumes the two input linked grids have the same dimensions. May modify inputs."""
    # take linked_grid_a and multiply each of its vlaues by the corresponding one in b
    row_a = linked_grid_a.head
    row_b = linked_grid_b.head
    while row_a is not None:
        node_a = row_a
        node_b = row_b
        while node_a is not None:
            node_a.data *= node_b.data
            node_a = node_a.nextX
            node_b = node_b.nextX
        row_a = row_a.nextY
        row_b = row_b.nextY

    return linked_grid_a
    
    raise NotImplementedError("Implement this function")