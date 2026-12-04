with open("Day 3.txt") as f:
    grid = [line.strip() for line in f if line.strip()]
    
rows = len(grid)
cols = len(grid[0]) if rows else 0
count = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] != '#':
            continue
        max_size = min(rows - 1 - r, cols - 1 - c)
        for s in range(1, max_size + 1):
            if (
                grid[r][c + s] == "#"
                and grid[r + s][c] == "#"
                and grid[r + s][c + s] == "#"
            ):
                count += 1
                
print(count)