import os
import sys


def solve(data):
    tok = data.split()
    if not tok:
        return ""
    idx = 1
    out = []
    for _ in range(int(tok[0])):
        r = int(tok[idx])
        c = int(tok[idx + 1])
        idx += 2
        w = c + 2
        grid = bytearray(b"#" * ((r + 2) * w))
        start = -1
        goal = -1
        for i in range(r):
            row = tok[idx]
            idx += 1
            base = (i + 1) * w + 1
            grid[base:base + c] = row
            if start < 0:
                p = row.find(83)
                if p >= 0:
                    start = base + p
            if goal < 0:
                p = row.find(69)
                if p >= 0:
                    goal = base + p
        grid[start] = 35
        queue = [start]
        append = queue.append
        head = 0
        dist = 0
        ans = -1
        while head < len(queue) and ans < 0:
            dist += 1
            end = len(queue)
            while head < end:
                p = queue[head]
                head += 1
                nb = p - 1
                if grid[nb] != 35:
                    if nb == goal:
                        ans = dist
                        break
                    grid[nb] = 35
                    append(nb)
                nb = p + 1
                if grid[nb] != 35:
                    if nb == goal:
                        ans = dist
                        break
                    grid[nb] = 35
                    append(nb)
                nb = p - w
                if grid[nb] != 35:
                    if nb == goal:
                        ans = dist
                        break
                    grid[nb] = 35
                    append(nb)
                nb = p + w
                if grid[nb] != 35:
                    if nb == goal:
                        ans = dist
                        break
                    grid[nb] = 35
                    append(nb)
        out.append(str(ans))
    return "\n".join(out) + "\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        stem = name[:-3] if name.endswith(".in") else name
        with open("/output/" + stem + ".out", "w") as f:
            f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
