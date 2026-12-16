import sys
from collections import deque

SHAPES = [frozenset('NS'), frozenset('EW'), frozenset('SE'),
          frozenset('SW'), frozenset('NE'), frozenset('NW')]
CH = ['|', '-', 'F', '7', 'L', 'J']
COST = [2, 3, 5, 7, 11, 13]
EMPTY_BIT = 1 << 6
FULL = (1 << 7) - 1
SHAPE_BITS = FULL & ~EMPTY_BIT
OPP = {'N': 'S', 'S': 'N', 'E': 'W', 'W': 'E'}
DIRS = {'N': (-1, 0), 'S': (1, 0), 'E': (0, 1), 'W': (0, -1)}
HAS = {d: sum(1 << k for k, s in enumerate(SHAPES) if d in s) for d in 'NSEW'}


def solve(text):
    grid = [l.strip() for l in text.splitlines() if l.strip()]
    R, C = len(grid), len(grid[0])
    N = R * C
    NB = [[] for _ in range(N)]
    dom = [0] * N
    for r in range(R):
        for c in range(C):
            i = r * C + c
            for d, (dr, dc) in DIRS.items():
                rr, cc = r + dr, c + dc
                j = rr * C + cc if 0 <= rr < R and 0 <= cc < C else -1
                NB[i].append((d, j))
            ch = grid[r][c]
            if ch == '#':
                dom[i] = EMPTY_BIT
            elif ch == '.':
                dom[i] = SHAPE_BITS
            else:
                dom[i] = 1 << CH.index(ch)

    trail = []
    queue = list(range(N))

    def setdom(i, m):
        trail.append((i, dom[i]))
        dom[i] = m
        for _, j in NB[i]:
            if j >= 0:
                queue.append(j)
        queue.append(i)

    def undo(n):
        del queue[:]
        while len(trail) > n:
            i, m = trail.pop()
            dom[i] = m

    def allowed(i, k):
        s = SHAPES[k] if k < 6 else frozenset()
        for d, j in NB[i]:
            if d in s:
                if j < 0 or not (dom[j] & HAS[OPP[d]]):
                    return False
            elif j >= 0 and not (dom[j] & ~HAS[OPP[d]] & FULL):
                return False
        return True

    def propagate():
        while queue:
            i = queue.pop()
            m = dom[i]
            nm = 0
            for k in range(7):
                if (m >> k) & 1 and allowed(i, k):
                    nm |= 1 << k
            if nm == 0:
                del queue[:]
                return False
            if nm != m:
                setdom(i, nm)
        return True

    def loop_ok():
        fixed = [False] * N
        possible_traces = 0
        for i in range(N):
            m = dom[i]
            if m & SHAPE_BITS:
                possible_traces += 1
            if m and not (m & (m - 1)) and m != EMPTY_BIT:
                fixed[i] = True
        seen = [False] * N
        for s0 in range(N):
            if not fixed[s0] or seen[s0]:
                continue
            seen[s0] = True
            comp = [s0]
            closed = True
            k = 0
            while k < len(comp):
                i = comp[k]
                k += 1
                shape = SHAPES[dom[i].bit_length() - 1]
                for d, j in NB[i]:
                    if d in shape:
                        if j < 0 or not fixed[j]:
                            closed = False
                        elif not seen[j]:
                            seen[j] = True
                            comp.append(j)
            if closed and possible_traces > len(comp):
                return False
        return True

    def single_loop():
        traces = [i for i in range(N) if dom[i] & SHAPE_BITS]
        seen = {traces[0]}
        dq = deque([traces[0]])
        while dq:
            i = dq.popleft()
            shape = SHAPES[dom[i].bit_length() - 1]
            for d, j in NB[i]:
                if d in shape and j not in seen:
                    seen.add(j)
                    dq.append(j)
        return len(seen) == len(traces)

    def finish():
        total = 0
        for i in range(N):
            m = dom[i]
            if m & SHAPE_BITS:
                k = m.bit_length() - 1
                r, c = divmod(i, C)
                total += COST[k] * (1 + r + 1000 * c)
        return total

    if not propagate():
        return (None,)
    stack = []
    nodes = 0
    while True:
        nodes += 1
        if nodes % 500 == 0:
            sys.stderr.write(f"nodes {nodes} depth {len(stack)}\n")
        ok = loop_ok()
        if ok:
            best, bc = None, 99
            for i in range(N):
                m = dom[i]
                if m & (m - 1):
                    pc = bin(m).count('1')
                    if pc < bc:
                        bc, best = pc, i
                        if pc == 2:
                            break
            if best is None:
                if single_loop():
                    return (finish(),)
            else:
                opts = [k for k in range(7) if (dom[best] >> k) & 1]
                stack.append([len(trail), best, opts, 1])
                setdom(best, 1 << opts[0])
                if propagate():
                    continue
        # backtrack to the most recent branch with an untried option
        while True:
            if not stack:
                return (None,)
            tl, best, opts, idx = stack[-1]
            undo(tl)
            if idx < len(opts):
                stack[-1][3] = idx + 1
                setdom(best, 1 << opts[idx])
                if propagate():
                    break
            else:
                stack.pop()


if __name__ == '__main__':
    print(solve(open(sys.argv[1] if len(sys.argv) > 1 else 'Day 9.txt').read())[0])
