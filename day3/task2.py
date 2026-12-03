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
    [".","#",".",".","."],
    [".",".",".",".","#"],
    [".",".",".",".","."],
    ["#",".",".",".","."],
    [".",".",".","#","."]
]

testGrid3 = [
    [".",".","#",".","."],
    [".",".",".",".","."],
    ["#",".",".",".","#"],
    [".",".",".",".","."],
    [".",".","#",".","."]
]

testGrid4 = [
    [".",".",".",".","#",".","."],
    [".",".",".",".",".",".","."],
    ["#",".",".",".",".",".","."],
    [".",".",".",".",".",".","."],
    [".",".",".",".",".",".","#"],
    [".",".",".",".",".",".","."],
    [".",".","#",".",".",".","."]
]

testGrid5 = [
    ["#","#","#","#","#","#","#"],
    ["#","#","#","#","#","#","#"],
    ["#","#","#","#","#","#","#"],
    ["#","#","#","#","#","#","#"],
    ["#","#","#","#","#","#","#"],
    ["#","#","#","#","#","#","#"],
    ["#","#","#","#","#","#","#"]
]

testGrid6 = [
    ["#",".",".","#",".",".","#"],
    [".",".",".",".",".",".","."],
    [".",".",".",".",".",".","."],
    ["#",".",".","#",".",".","#"],
    [".",".",".",".",".",".","."],
    [".",".",".",".",".",".","."],
    ["#",".",".","#",".",".","#"],
]

testGrid7 = [
    [".",".","#",".",".",".","."],
    [".",".",".",".","#",".","."],
    [".","#",".",".",".",".","#"],
    [".",".",".","#",".",".","."],
    ["#",".",".",".",".","#","."],
    [".",".","#",".",".",".","."],
    [".",".",".",".","#",".","."],
]

testGrid8 = [
    ["#",".","#","#","#"],
    [".","#","#",".","#"],
    ["#","#",".","#","#"],
    [".","#",".","#","."],
    [".","#","#",".","#"]
]

testGrid9 = [
    [".",".","#","#","."],
    [".",".","#",".","#"],
    ["#",".",".","#","#"],
    [".",".",".",".","."],
    [".",".","#",".","."]
]




grid = []
squareCounter = 0

with open(sys.argv[1], "r") as f:
    for line in f:
        row = [ch for ch in line.strip()]
        print(row)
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


            # --- Grid aligned ---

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


            # --- Roatated ---

            # Cannot be rotated if tree is on grid edge
            if cell == 0:
                continue

            #  -- Diamond --

            cellOffset = 1
            rowOffset = 1
        
            # Check if there are trees on the next rows
            for nextRow in range(row + 1, len(grid)):

                if cell - cellOffset < 0 or cell + cellOffset >= len(grid[row]) or nextRow + rowOffset >= len(grid):
                    break

                if grid[nextRow][cell - cellOffset] == TREE and grid[nextRow][cell + cellOffset] == TREE and grid[nextRow + rowOffset][cell] == TREE:
                    squareCounter += 1


                rowOffset += 1
                cellOffset += 1

                

            #  -- Rhombus -- 
                        
            offset = 0

            for nextRow in range(row + 1, len(grid)):
                for nextCell in range(0, len(grid[nextRow])):

                    # Skip same column as found tree
                    if nextCell == cell:
                        continue

                    offset = max(nextCell - cell, cell - nextCell)
                    
                    if grid[nextRow][nextCell] == TREE:                        
                        for cornerCell in range (0, len(grid[nextRow])):

                            if cornerCell + offset >= len(grid[row]) or nextRow + offset >= len(grid) or (nextCell > cell and cornerCell > cell) or (nextCell < cell and cornerCell > cell):
                                continue

                            # Skip same column as found trees
                            if cornerCell == nextCell or cornerCell == cell :
                                continue

                            if nextCell > cell and (grid[row + offset][cornerCell] == TREE and grid[nextRow + offset][cornerCell + offset] == TREE and cornerCell + offset != cell and row + offset > nextRow and cornerCell < cell and cell - cornerCell <= offset):
                                
                                if (nextRow - row > 1 and cell - cornerCell < 2) or (nextRow - row == 1 and nextCell - cornerCell > 1 and offset > 2 and cell - cornerCell > 1):
                                    continue
                                
                                squareCounter += 1




                            if nextCell < cell and (grid[row + offset][cornerCell + offset] == TREE and grid[nextRow + offset][cornerCell] == TREE and row + offset > nextRow and cornerCell + offset > nextCell and cell - cornerCell <= offset):
                                if (nextRow - row > 1 and cornerCell - nextCell < 2) or (nextRow - row == 1 and cornerCell - nextCell > 1):
                                    continue
                                
                                squareCounter += 1


print("Amount of squares:", squareCounter)
