from collections import deque

def solve(puzzle_input: str) -> int:
    regions = puzzle_input.strip().split("\n\n")
    total_product = 1

    for region in regions:
        grid = [list(line) for line in region.splitlines()]
        rows, cols = len(grid), len(grid[0])

        robots = []
        shelters = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '@':
                    robots.append((r, c))
                elif grid[r][c] == 'S':
                    shelters.append((r, c))

        n_robots = len(robots)
        n_shelters = len(shelters)
        inf = 10**9
        cost_matrix = [[inf] * n_shelters for _ in range(n_robots)]

        for i, (sr, sc) in enumerate(robots):
            visited = {(sr, sc): 0}
            queue = deque([(sr, sc, 0)])
            while queue:
                r, c, dist = queue.popleft()
                if (r, c) in shelters:
                    j = shelters.index((r, c))
                    cost_matrix[i][j] = dist

                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
                        if (nr, nc) not in visited:
                            visited[(nr, nc)] = dist + 1
                            queue.append((nr, nc, dist + 1))

        best_cost = inf
        used = [False] * n_shelters

        def backtrack(robot_idx: int, current_cost: int) -> None:
            nonlocal best_cost
            if current_cost >= best_cost:
                return
            if robot_idx == n_robots:
                best_cost = current_cost
                return
            for s_idx in range(n_shelters):
                if not used[s_idx]:
                    used[s_idx] = True
                    backtrack(robot_idx + 1, current_cost + cost_matrix[robot_idx][s_idx])
                    used[s_idx] = False

        backtrack(0, 0)
        total_product *= best_cost

    return total_product

if __name__ == "__main__":
    with open("Day 10.txt", "r", encoding="utf-8") as f:
        print(solve(f.read()))