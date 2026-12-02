import sys

positions = "roygbv"

pos = 0
totalDistance = 0

instructions = ""

with open(sys.argv[1], "r") as f:
    for i in f:
        instructions += i.strip()
        break

for i in instructions:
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