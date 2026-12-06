from collections import defaultdict, deque
from math import isqrt
from fractions import Fraction

graph = defaultdict(set)
for line in open("Day 6.txt").read().strip().splitlines():
    node, rest = line.split("-")
    for neighbor in rest.split(","):
        graph[node].add(neighbor)
        graph[neighbor].add(node)

n = isqrt(len(graph))

#Part 1
corners = [v for v in graph if len(graph[v]) == 2]

all_dists = []
for corner in corners:
    dist = {corner: 0}
    q = deque([corner])
    while q:
        cur = q.popleft()
        for neighbor in graph[cur]:
            if neighbor not in dist:
                dist[neighbor] = dist[cur] + 1
                q.append(neighbor)
    all_dists.append(dist)

for v in graph:
    if all(d[v] == n - 1 for d in all_dists):
        print(v)
        break

#Part 2
targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

start = next(v for v in graph if len(graph[v]) == 2)
row = [start]
placed = {start}
while len(row) < n:
    nxt = next(x for x in graph[row[-1]] if x not in placed and len(graph[x]) < 4)
    row.append(nxt)
    placed.add(nxt)
grid = [row]

for r in range(1, n):
    row = []
    for above in grid[r - 1]:
        below = next(x for x in graph[above] if x not in placed)
        row.append(below)
        placed.add(below)
    grid.append(row)

pos = {grid[r][c]: (r, c) for r in range(n) for c in range(n)}

r1, c1 = pos["1"]
r2, c2 = pos["2"]
r3, c3 = pos["3"]
a1, b1 = r3 - r1, c3 - c1
a2, b2 = r2 - r1, c2 - c1
det = a1 * b2 - a2 * b1
p1, p2, p3 = targets["1"], targets["2"], targets["3"]
d3 = (p3[0] - p1[0], p3[1] - p1[1])
d2 = (p2[0] - p1[0], p2[1] - p1[1])
u = [Fraction(b2 * d3[i] - b1 * d2[i], det) for i in range(2)]
v = [Fraction(a1 * d2[i] - a2 * d3[i], det) for i in range(2)]
print("u =", u, " v =", v)

# Place light 2026
r, c = pos["2026"]
x = p1[0] + (r - r1) * u[0] + (c - c1) * v[0]
y = p1[1] + (r - r1) * u[1] + (c - c1) * v[1]
print(f"{x},{y}")