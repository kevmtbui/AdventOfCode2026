from collections import defaultdict, deque
from math import isqrt

graph = defaultdict(set)
for line in open("Day 6.txt").read().strip().splitlines():
    node, rest = line.split("-")
    for neighbor in rest.split(","):
        graph[node].add(neighbor)
        graph[neighbor].add(node)

n = isqrt(len(graph))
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