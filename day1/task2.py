import sys

id_dict = {}

with open(sys.argv[1], encoding="utf-8") as f:
    for line in f:
        key = line.strip()
        if key == '':
            continue
        if key in id_dict:
            id_dict[key] += 1
        else:
            id_dict[key] = 1

asc_ids = {k: v for k, v in sorted(id_dict.items(), key=lambda item: item[1])}


counter = 0
output = 1

for id in asc_ids.keys():
    if counter == 3:
        break

    output *= int(id)
    counter += 1

print(output)
