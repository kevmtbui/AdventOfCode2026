barcode_2 = ""
barcode_1 = []

with open("Day 4.txt") as f:
    for line in f:
        barcode = line.strip()
        barcode_1.append(barcode)
        barcode_2 += barcode


#Part 1
instructions = 0
for barcode in barcode_1:
    for k in range(1, len(barcode) + 1):
        d = {}
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            slot = i % k
            if slot in d and d[slot] != c:
                break
            d[slot] = c
        else:
            instructions += k
            break

       
#Part 2
instructions = 0
for k in range(1, len(barcode_2) + 1):
        d = {}
        for i, c in enumerate(barcode_2):
            if c == "?":
                continue
            slot = i % k
            if slot in d and d[slot] != c:
                break
            d[slot] = c
        else:
            instructions += k
            break

print(instructions)
        
            
            