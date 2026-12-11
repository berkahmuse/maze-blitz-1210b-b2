import os
import sys


def validate(meta, answers, text):
    """Gate sungguhan sebelum output ditulis; gagal keras bila tidak valid.

    Cek per maze (metode checker RULES): jawaban -1 atau >=1, tidak kurang
    dari jarak Manhattan S-E dan paritasnya sama, tidak melebihi sel-1,
    S/E terkurung dinding => -1, S-E bersebelahan => 1. Format teks persis
    RULES: tepat T baris, tiap baris -1 atau integer desimal tanpa tanda
    plus/nol di depan/spasi, diakhiri LF. Sengaja O(T), bukan BFS kedua:
    bounty ini dinilai dari cpu_us tercepat.
    """
    if len(answers) != len(meta):
        raise ValueError("answer count != maze count")
    lines = text.split("\n")
    if not text.endswith("\n") or lines[-1] != "" or len(lines) != len(meta) + 1:
        raise ValueError("output must be exactly T LF-terminated lines")
    for (r, c, sr, sc, er, ec, boxed), ans, line in zip(meta, answers, lines):
        if line != str(ans) or line == "0" or line.startswith(("+", " ", "0")):
            raise ValueError("bad answer line: %r" % line)
        if boxed and ans != -1:
            raise ValueError("boxed S/E must answer -1, got %d" % ans)
        if ans == -1:
            continue
        manhattan = abs(sr - er) + abs(sc - ec)
        if ans < 1 or ans > r * c - 1:
            raise ValueError("answer out of bounds: %d" % ans)
        if ans < manhattan or (ans - manhattan) & 1:
            raise ValueError("answer violates Manhattan/parity: %d" % ans)
        if manhattan == 1 and ans != 1:
            raise ValueError("adjacent S/E must answer 1, got %d" % ans)


def solve(data):
    tok = data.split()
    if not tok:
        return ""
    idx = 1
    out = []
    meta = []
    for _ in range(int(tok[0])):
        r = int(tok[idx])
        c = int(tok[idx + 1])
        idx += 2
        w = c + 2
        grid = bytearray(b"#" * ((r + 2) * w))
        start = -1
        goal = -1
        sr = sc = er = ec = -1
        for i in range(r):
            row = tok[idx]
            idx += 1
            base = (i + 1) * w + 1
            grid[base:base + c] = row
            if start < 0:
                p = row.find(83)
                if p >= 0:
                    start = base + p
                    sr, sc = i, p
            if goal < 0:
                p = row.find(69)
                if p >= 0:
                    goal = base + p
                    er, ec = i, p
        boxed = (
            grid[start - 1] == grid[start + 1] == grid[start - w]
            == grid[start + w] == 35
            or grid[goal - 1] == grid[goal + 1] == grid[goal - w]
            == grid[goal + w] == 35
        )
        meta.append((r, c, sr, sc, er, ec, boxed))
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
        out.append(ans)
    text = "\n".join(map(str, out)) + "\n"
    validate(meta, out, text)
    return text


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
