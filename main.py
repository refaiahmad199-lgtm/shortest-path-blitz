import sys
from heapq import heappop, heappush


def solve() -> None:
    data = sys.stdin.buffer.read()
    if not data:
        return
    nums = None
    if len(data) > 200_000:
        try:
            import numpy as np

            nums = np.fromstring(data, dtype=np.int64, sep=" ").tolist()
        except Exception:
            nums = None
    if nums is None:
        nums = list(map(int, data.split()))
    if len(nums) < 3:
        return
    n, m, q = nums[0], nums[1], nums[2]
    # Node ids may be 0-based or 1-based; using them as-is with an
    # n+1 sized graph is correct under either convention.
    size = n + 1
    adj = [[] for _ in range(size)]
    max_w = 0
    idx = 3
    end = idx + 3 * m
    it = iter(nums[idx:end])
    for u, v, w in zip(it, it, it):
        if 0 <= u < size and 0 <= v < size:
            # Packed edge (v in high bits, w in low 64): one int per
            # edge iterates faster than tuples.
            adj[u].append((v << 64) | w)
            if w > max_w:
                max_w = w
    idx = end
    queries = []
    by_source = {}
    for qi in range(q):
        if idx + 1 >= len(nums):
            break
        s, t = nums[idx], nums[idx + 1]
        idx += 2
        queries.append((s, t))
        if s == t:
            continue
        bucket = by_source.get(s)
        if bucket is None:
            by_source[s] = {t}
        else:
            bucket.add(t)
    answers = {}
    dist = [0] * size
    stamp = [0] * size
    gen = 0
    # Dial's circular buckets also cover the all-zero-weight case (width 1).
    use_dial = max_w <= 64
    for s, targets in by_source.items():
        gen += 1
        remaining = set(targets)
        if not (0 <= s < size):
            for t in targets:
                answers[(s, t)] = -1
            continue
        dist[s] = 0
        stamp[s] = gen
        if use_dial:
            width = max_w + 1
            buckets = [[] for _ in range(width)]
            buckets[0].append(s)
            pending = 1
            d = 0
            while pending and remaining:
                bucket = buckets[d % width]
                if not bucket:
                    d += 1
                    continue
                while bucket:
                    u = bucket.pop()
                    pending -= 1
                    if stamp[u] != gen or dist[u] != d:
                        continue
                    if u in remaining:
                        remaining.discard(u)
                        answers[(s, u)] = d
                        if not remaining:
                            break
                    for e in adj[u]:
                        v = e >> 64
                        nd = d + (e & 0xFFFFFFFFFFFFFFFF)
                        if stamp[v] != gen or nd < dist[v]:
                            stamp[v] = gen
                            dist[v] = nd
                            buckets[nd % width].append(v)
                            pending += 1
                d += 1
        else:
            heap = [(0, s)]
            while heap and remaining:
                d, u = heappop(heap)
                if stamp[u] != gen or d != dist[u]:
                    continue
                if u in remaining:
                    remaining.discard(u)
                    answers[(s, u)] = d
                    if not remaining:
                        break
                for e in adj[u]:
                    v = e >> 64
                    nd = d + (e & 0xFFFFFFFFFFFFFFFF)
                    if stamp[v] != gen or nd < dist[v]:
                        stamp[v] = gen
                        dist[v] = nd
                        heappush(heap, (nd, v))
        for t in remaining:
            answers[(s, t)] = -1
    out = []
    for s, t in queries:
        out.append("0" if s == t else str(answers.get((s, t), -1)))
    sys.stdout.write("\n".join(out))
    if out:
        sys.stdout.write("\n")


if __name__ == "__main__":
    solve()
