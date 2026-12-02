import sys

with open(sys.argv[1]) as f:
    print(f)
    for i in f:
        print(i)