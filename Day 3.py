with open("Day 3.txt") as f:
    grid = [line.strip() for line in f if line.strip()]

rows = len(grid)
cols = len(grid[0]) if rows else 0
    
points = {
    (r, c)
    for r, row in enumerate(grid)
    for c, cell in enumerate(row)
    if cell == "#"
}

#Part 1
count = 0
for r, c in points:
    for s in range(1,min(rows - r, cols -c)):
        if (
            (r, c+s) in points
            and (r + s, c) in points
            and (r + s, c + s) in points
        ):
            count += 1

print(count)

#Part 2
points_list = list(points)
rotated_count = 0

for i, (r1, c1) in enumerate(points_list):
    for j in range(i + 1, len(points_list)):
        r2, c2 = points_list[j]
        dr, dc = r2 - r1, c2 - c1
        if dr == 0 or dc == 0:
            continue
        for pr, pc in ((-dc, dr), (dc, -dr)):
            if (r1 + pr, c1 + pc) in points and (r2 + pr, c2 + pc) in points:
                rotated_count += 1

count += rotated_count // 4
print(count)