import sys

TREE = "#"

grid = []
squareCounter = 0

with open(sys.argv[1], "r") as f:
    for line in f:
        row = [ch for ch in line.strip()]
        if row:  # CHANGED: guard against trailing blank lines
            grid.append(row)

# CHANGED: Collect all tree coordinates once for O(1) lookups
rows = len(grid)
cols = len(grid[0]) if rows > 0 else 0
trees = {
    (r, c)
    for r in range(rows)
    for c in range(len(grid[r]))
    if grid[r][c] == TREE
}

tree_list = list(trees)

# CHANGED: Treat every ordered pair (A, B) of distinct trees as a directed side
# and compute the two remaining corners C and D via a 90-degree rotation.
for i in range(len(tree_list)):
    r1, c1 = tree_list[i]
    for j in range(len(tree_list)):
        if i == j:
            continue
        r2, c2 = tree_list[j]

        dr = r2 - r1
        dc = c2 - c1

        # Perpendicular vector (-dc, dr) gives the two possible squares
        # sharing directed edge (r1, c1) -> (r2, c2).
        for pr, pc in ((-dc, dr), (dc, -dr)):
            r3, c3 = r2 + pr, c2 + pc
            r4, c4 = r1 + pr, c1 + pc

            if (r3, c3) in trees and (r4, c4) in trees:
                # CHANGED: Count each unique 4-corner square once by anchoring
                # on the lexicographically smallest corner and one edge direction.
                corners = ((r1, c1), (r2, c2), (r3, c3), (r4, c4))
                if (r1, c1) == min(corners) and (pr, pc) == (-dc, dr):
                    squareCounter += 1

print("Amount of squares:", squareCounter)