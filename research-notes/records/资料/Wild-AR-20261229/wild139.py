"""Proof check for Note 139. Only Python's standard library is needed.
Run python -B wild139.py from this directory. No SAT package is used.
"""
from functools import cache
from wild137 import D, ht, rev, mv, fibers, out, inc


def members(s):
    while s:
        bit = s & -s
        yield bit.bit_length() - 1
        s -= bit


def mask(xs):
    return sum(1 << x for x in set(xs))


def reflect(s):
    return mask(rev(x) for x in members(s))


def forbidden(s):
    # The shifts [1] and [-1] rotate the bit string by 12 positions.
    return ((s << 12 | s << 68) & ((1 << 80) - 1)) | (s >> 68) | (s >> 12)


# When x and y[-1] are positive, each fiber has at least one positive item.
triangles = [[] for x in D]
# When x is a source and y is selected, all items of all fibers are sources.
all_items = {}
for x in D:
    for y in out[x]:
        mids = fibers(x, y)
        all_items[x, y] = mask(z for middle in mids for z in middle)
        for middle in mids:
            triangles[x].append((1 << mv(y, -6), mask(middle)))
        # Dualization takes the fiber to the dual of the cofiber.
        assert sorted(sorted(mv(rev(z), -6) for z in a) for a in mids) == \
               sorted(sorted(a) for a in fibers(rev(y), rev(x)))


@cache
def force(s):
    """Add forced positive entries until no more additions. -1 = contradiction."""
    while True:
        bad = forbidden(s)
        if s & bad:
            return -1
        enlarged = s
        for x in members(s):
            for b, mid in triangles[x]:
                if s & b and not s & mid:
                    possible = mid & ~bad
                    if not possible:
                        return -1
                    if possible.bit_count() == 1:
                        enlarged |= possible
        if enlarged == s:
            return s
        s = enlarged


def choices(h, dual):
    """For each selected item, list the sets forced by individual witnesses."""
    if dual:
        h = reflect(h)
    step = [0] * 80
    for y in members(h):
        for x in inc[y]:
            step[x] |= all_items[x, y]

    def closure(x):
        total = todo = 1 << x
        while todo:
            bit = todo & -todo
            more = step[bit.bit_length() - 1]
            todo = (todo ^ bit) | (more & ~total)
            total |= more
        return reflect(total) if dual else total

    for y in members(h):
        yield {closure(x) for x in inc[y]}


def admissible(h):
    p = force(h)
    if p < 0:
        return False
    choices_left = []
    for dual in (False, True):
        for alternatives in choices(h, dual):
            options = {u for u in alternatives if force(p | u) >= 0}
            if not options:
                return False
            # Requiring a larger set of positives cannot help.
            minimal = [u for u in options
                       if not any(v != u and (v & u) == v for v in options)]
            if len(minimal) == 1:
                p = force(p | minimal[0])
            else:
                choices_left.append(minimal)
    choices_left.sort(key=len)

    def search(j, current):
        if j == len(choices_left):
            return True
        for u in choices_left[j]:
            larger = force(current | u)
            if larger >= 0 and search(j + 1, larger):
                return True
        return False

    return search(0, p)


def main():
    # A row consists of one center and three leaves. First row in low four bits.
    words = [0]
    for width in range(1, 7):
        words = [w + (digit << (4 * (width-1))) for w in words for digit in range(16)
                 if admissible(w + (digit << (4 * (width-1))))]
        print('width', width, 'words', len(words), flush=True)
        if width == 5:
            nodes = set(words)
    edges = [(w & ((1 << 20) - 1), w >> 4, 4 * (w >> 20).bit_count() - 3)
             for w in words]
    val = {v: 0 for v in nodes}
    for step in range(len(nodes) + 1):
        new = val.copy()
        for x, y, d in edges:
            new[y] = max(new[y], val[x] + d)
        if new == val:
            break
        val = new
    assert all(val[y] >= val[x] + d for x, y, d in edges)
    print('steps', step, 'potential distribution',
          {v: list(val.values()).count(v) for v in sorted(set(val.values()))})
    print('all edge inequalities verified')


if __name__ == '__main__':
    main()
