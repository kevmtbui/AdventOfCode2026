rules = [line.split() for line in open("Day 7.txt") if line.strip()]
known = {}

#Part 1 
while "X" not in known:
    for name, _, how, *rest in rules:
        if how == "at":
            known[name] = tuple(map(int, rest[0].split(",")))
        elif how == "between":
            a, b = rest[0], rest[2]
            if a in known and b in known:
                known[name] = ((known[a][0] + known[b][0]) // 2, (known[a][1] + known[b][1]) // 2)
        elif rest[1] in known:
            dx, dy = map(int, how.split(","))
            known[name] = (known[rest[1]][0] + dx, known[rest[1]][1] + dy)
    print(len(known))
print(*known["X"], sep=",")
