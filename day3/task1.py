import sys

TREE = "#"
GROUND = "."

testGrid1 = [
    ["#",".",".",".","#"],
    [".",".",".",".","."],
    [".",".",".",".","."],
    [".",".",".",".","."],
    ["#",".",".",".","#"]
]

testGrid2 = [
    ["#",".","#","#","#"],
    [".","#","#",".","#"],
    ["#","#",".","#","#"],
    [".","#",".","#","."],
    [".","#","#",".","#"]
]

testGrid3 = [
    [".",".",".",".","."],
    [".",".",".",".","."],
    [".","#","#",".","."],
    [".","#","#",".","."],
    [".",".",".",".","."]
]

testGrid4 = [
    ["#",".","#",".","#"],
    [".",".",".",".","."],
    ["#",".","#",".","#"],
    [".",".",".",".","."],
    ["#",".","#",".","#"]
]

testGrid5 = [
    ["#","#","#","#","#"],
    ["#","#","#","#","#"],
    ["#","#","#","#","#"],
    ["#","#","#","#","#"],
    ["#","#","#","#","#"]
]


grid = []
squareCounter = 0

with open(sys.argv[1], "r") as f:
    for line in f:
        row = [ch for ch in line.strip()]
        grid.append(row)
        
# Check each row
for row in range(0, len(grid)):

    # Cannot be sqare from bottom row
    if row == len(grid) - 1:
        break

    # Check each cell in each row
    for cell in range(0, len(grid[row])):

        # Cannot be sqare from last cell
        if cell == len(grid[row]) - 1:
            break

        # Only proceed of current cell is a tree
        if grid[row][cell] == TREE:

            squareSpacing = 1

            # Check if there is are trees further down the row
            for nextCell in range(cell + 1, len(grid[row])):

                # Can be no square if spacing larger than rows left
                if row + squareSpacing >= len(grid):
                    break

                # Only proceed if it finds a tree
                if grid[row][nextCell] == TREE and grid[row + squareSpacing][cell] == TREE and grid[row + squareSpacing][nextCell] == TREE:
                    squareCounter += 1

                squareSpacing += 1

print("Amount of squares:", squareCounter)
