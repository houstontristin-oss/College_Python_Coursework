"""
Tristin Houston
Final Coding Challenge
write a function named sum_grid(grid)
"""

def sum_grid(grid):
    # empty grid handling
    if not grid:
        return []

    rows = len(grid)
    cols = len(grid[0])

    # make new grid for results
    result = [[0 for _ in range(cols)] for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            total = grid[row][col]

            if row > 0:
                total += grid[row-1][col]
                if row < rows - 1:
                    total += grid[row+1][col]
                    if col > 0:
                        total += grid[row][col-1]
                        if col < cols - 1:
                            total += grid[row][col+1]

            result[row][col] = total

        return result

# ------- test cases ---------

def test_one():
    """ positive test: 3x3 grid to check normal behavior"""
    grid = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8]
    ]

    expected = [
        [0+1+3, 1+0+2+4, 2+1+5],
        [3+0+4+6, 4+1+3+5+7, 5+2+4+8],
        [6+3+7, 7+6+4+8, 8+5+7]
    ]
    result = sum_grid(grid)

    if result == expected:
        print("PASSED")
    else:
        print("FAILED")

def test_two():
    """ edge case: empty grid should return empty grid"""
    grid = []
    expected = []
    result = sum_grid(grid)

    if result == expected:
        print("PASSED")
    else:
        print("FAILED")

def test_three():
    """ edge case: no neighbors"""
    grid = [[5]]
    expected = [[5]]
    result = sum_grid(grid)

    if result == expected:
        print("PASSED")
    else:
        print("FAILED")

test_one()
test_two()
test_three()
