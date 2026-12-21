def partitions(n, cap):
    if n == 0:
        yield ()
    for b in range(1, min(n, cap)+1):
        for t in partitions(n-b, b):
            yield (b,) + t

def domain(k):
    if k == 4:
        for n in range(1, 16):
            yield from partitions(n, 7)
    else:
        for c in range(k+1, 2*k):
            for t in partitions(c, c):
                for a in range(t[0], k*(k-2)):
                    yield (a,) + t

def sigma(t):
    return 2*sum(t) - t[0] - t[1]

def good(x, k):
    return x % k <= x // k

def delete(t, k):
    for i, b in enumerate(t):
        u = sorted(t[:i] + (b-1,) + t[i+1:], reverse=True)
        if good(sum(t)-b, k) and sigma(u) >= k*k-1:
            return True
    return False

def cycle(t, k):
    a, c = t[0], sum(t[1:])
    e = (c*c - sum(b*b for b in t[1:])) // 2
    M = (e+c-1) // c
    for d in range(a+1):
        w = c*d + e
        p = min(w//k, a)
        if good(a-d,k) and d+M <= p and w <= p*min(c,k+1):
            return True
    return False


cards = {
 4: """4.4.4.4.4.4.4.4.4 5.5.5.5.5.5.5.5.5.5.8.8 04.4.4.4.4.5.5.5
 44.44.44.4.4.5.5 44.44.44.44.4.5 44.44.44.44.44
 444.4.4.4.4.4.5.5 444.44.4.4.4.4.5 444.44.44.4.4.4
 044.44.44.55.5 444.444.444.5.5 444.444.444.45""",
 5: """5555566.6.6.6.6.6.6.6.A.A 55555566.6.6.6.6.6.6.A.A.A
 55555556.66.6.6.6.6.A.A.A 55555555.66.66.6.6.A.A.A
 55555555.56.66.66.A.A.A 55555566.66.66.66.6A.A
 555555555.66.66.6.A.A.A.A 555555555.56.66.6A.A.A.A
 555555566.66.66.66.AA.A 555555555.566.6.6.A.A.A.A
 555555555.556.66.A.A.A.A 555555556.666.66.6A.A.A
 555555555.666.66.6A.AA 555555555.666.666.A.A.A
 555555555.566.666.AA.A"""}

for k in range(4, 9):
    T = {t for t in domain(k) if len(t) >= 3 and sigma(t) >= k*k-1}
    U = {t for t in T if not delete(t,k)}
    R = {t for t in U if not cycle(t,k)}
    for word in cards.get(k, "").split():
        rows = word.split(".")
        R.remove(tuple(map(len, rows)))
        z = []
        for row in rows:
            for i, x in enumerate(sorted(int(h,16) for h in row)):
                assert good(x,k)
                z.append(x+i)
        v = 0
        for j, x in enumerate(sorted(z)):
            v += x-j
            assert v >= 0
        assert v == 0
    assert not R
    print(k, len(T), len(U), len(cards.get(k,"").split()))
