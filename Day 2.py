colors = "roygbv"
cur = 0
total = 0

with open("Day 2.txt") as f:
    program = f.read()
    
    
#Part 1     
for char in program:
    nxt = colors.index(char)
    dist = (nxt - cur) % 6 or 6
    total += dist
    cur = nxt
    
print(total)


#Part 2
cur = 0
total = 0

counts = [0] * 6
for ch in program:
    counts[colors.index(ch)] += 1

steps = sum(counts)
for i in range(steps):
    for dist in  range(6,0,-1):
        nxt = (cur + dist) % 6
        if counts[nxt] > 0:
            counts[nxt] -= 1
            total += dist
            cur = nxt
            break
        
print(total)