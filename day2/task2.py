import sys

positions = "roygbv"

instructions = ""

instrDict = {}
optimalInstructions = ""

pos = 0
totalDistance = 0

with open(sys.argv[1], "r") as f:
    for i in f:
        instructions += i.strip()
        break


# First create a map to know how many of each instruction type
for i in instructions:
    if i in instrDict:
        instrDict[i] += 1
    else:
        instrDict[i] = 1

furthestAwayPos = len(positions) - 1
furthestAway = positions[furthestAwayPos]
lastMove = "r"
lastMovePos = 0

# Rarrange instructions for furthest travel distance
while len(instrDict) > 0:

    if furthestAway == 0:
        break

    # Collect all the reds immediately
    if "r" in instrDict:
        optimalInstructions += "r"
        
        if instrDict["r"] > 1:
            instrDict["r"] -= 1
        else:
            del instrDict["r"]

    elif furthestAway in instrDict:
        optimalInstructions += furthestAway

        if instrDict[furthestAway] > 1:
            instrDict[furthestAway] -= 1
        else:
            del instrDict[furthestAway]

    else:
        furthestAwayPos -= 1
        furthestAway = positions[furthestAwayPos]


    
for i in optimalInstructions:
    #Exits if instructions not correct
    if i not in positions:
        print("Error: Bad instructions")
        break


    distanceThisInstruction = 1

    # Move away from the current instruction to avoid double registering of instructions
    if pos == 5:
        pos = 0
    else:
        pos += 1

    # Iterate until it finds matching instruction
    while i != positions[pos]:
        if pos == 5:
            pos = 0
        else:
            pos += 1
        distanceThisInstruction += 1


    totalDistance += distanceThisInstruction

print(totalDistance)