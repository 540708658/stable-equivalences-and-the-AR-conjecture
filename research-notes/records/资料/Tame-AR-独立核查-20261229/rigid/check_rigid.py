"""有限算术反验及原始版本索引。只检验计数与符号，不生成代数。"""
from collections import Counter
from csv import DictReader, writer
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import json
import re


HERE = Path(__file__).resolve().parent
PACKAGE = HERE.parent.parent / "Tame-AR-Codex-2026-12-29"


def dot(x, y):
    return sum(value * y.get(index, 0) for index, value in x.items())


def check_repetitions():
    """T340 的两处重合、同根、反根、重复列均允许。"""
    roots = []
    for width in (1, 2):
        for support in combinations(range(3), width):
            for signs in product((-1, 1), repeat=width):
                roots.append(dict(zip(support, signs)))
    tested = 0
    for cols in combinations_with_replacement(roots, 4):
        c = sum(len(x) == 2 and x.keys() == y.keys() and dot(x, y) == 0
                for x, y in combinations(cols, 2))
        occurrence = [sum(j in col for col in cols) for j in range(3)]
        total = sum(occurrence)
        delta = 2 * total - 2 * sum(abs(dot(x, y)) for x, y in combinations(cols, 2))
        assert 3 * (total - 9) == 4 * c - delta - sum((v - 3)**2 for v in occurrence)
        tested += 1
    return tested


def check_periods():
    """T342 中有两条正循环、两条负循环，允许前部只出现一处。"""
    accepted = Counter()
    tested = 0
    for m in range(1, 13):
        n = 2 * m
        places = [(c, i) for c in range(4) for i in range(n)]

        def move_nu(x):
            # c=0,1 正，c=2,3 负。每个奇偶圈的符号可独立改基。
            return {(c, (j + 2) % n): v * (-1 if j + 2 >= n and c >= 2 else 1)
                    for (c, j), v in x.items()}

        for size in (1, 2):
            for indices in combinations(places, size):
                for signs in product((-1, 1), repeat=size):
                    tested += 1
                    root = dict(zip(indices, signs))
                    y = move_nu(root)
                    ell = 1
                    while y != root and not dot(root, y):
                        y = move_nu(y)
                        ell += 1
                        assert ell <= 2 * m
                    if y != root:
                        continue
                    colors = [c for c, i in indices]
                    if ell == 2 * m:
                        assert size == 2 and sum(c >= 2 for c in colors) == 1
                        accepted["2m"] += 1
                    elif ell == m:
                        assert all(c < 2 for c in colors)
                        if size == 2 and colors[0] == colors[1]:
                            assert (indices[1][1] - indices[0][1]) % 2 == 1
                        accepted["m"] += 1
                    else:
                        assert 2 * ell == m and size == 2 and colors[0] == colors[1] < 2
                        assert indices[1][1] - indices[0][1] == m
                        accepted["m/2"] += 1
    return tested, accepted


def check_two_arrows():
    """T347、T350 的四种实际箭方向均检验。"""
    tested = 0
    admitted = Counter()
    unsigned_triangles = []
    for m in range(1, 13):
        R = 2 * m
        sign = (-1)**m
        for a, b, alpha, beta in product(range(R), range(R), (-1, 1), (-1, 1)):
            # 长轨在原表各占一正一负，第一根两处都取在下标零。
            # a,b 为第二根离第一根的反向移动量，alpha,beta 吸收过切口时的首个符号。
            for common_positive, common_negative in product((False, True), repeat=2):
                profile = Counter()
                if common_positive:
                    profile[a] += alpha
                    profile[a + R] += sign * alpha
                if common_negative:
                    profile[b] += beta
                    profile[b + R] -= sign * beta
                for first, second in product((0, 1), repeat=2):
                    tested += 1
                    want = Counter({(-first) % (2 * R): 1, R - second: sign})
                    if profile == want:
                        assert common_positive and not common_negative and first == second
                        admitted["T347"] += 1
        possible = set()
        for a, b, alpha, beta in product(range(2 * R), range(2 * R), (-1, 1), (-1, 1)):
            # 混合分支的同一对长轨在对端各占两个正循环。
            profile = Counter()
            profile[a] += alpha
            profile[b] += beta
            for first, second in product((0, 1), repeat=2):
                tested += 1
                want = Counter({(-first) % (2 * R): 1, R - second: sign})
                if profile == want:
                    difference = (a - b) % (2 * R)
                    assert difference in (R - 1, R, R + 1) and alpha * beta == sign
                    admitted["T350"] += 1
                    possible.add((difference, alpha * beta))
        assert possible == {(j, sign) for j in (R - 1, R, R + 1)}
        unsigned = False
        for (a, u), (b, v) in combinations(possible, 2):
            if (a - b) % (2 * R) in (R - 1, R, R + 1):
                unsigned = True
                assert ((a - b) % (2 * R), u * v) not in possible
        if unsigned:
            unsigned_triangles.append(m)
    assert unsigned_triangles == [1]
    return tested, admitted, unsigned_triangles


def check_package():
    """索引仅列核查中涉及的原稿，文件校验不表示每篇正文均在本分支逐行重证。"""
    ids = {1, 10, 24, 41, 68, 84, 86, 159, 164, 165, 166, 168, 169, 170, 171,
           174, 180, 181, 182, 185, 216, 221, 227, 232, 233, 234, 235, 236, 237,
           239, 240, 241, 245, 246, 264, 265, 266, 267, 270, 271, 272, 273,
           275, 276, 277, 278, 279, 280, 282, 283, 284, 285, 288, 292, 295, 296,
           300, 305, 309, 311, 312, 313, 315, 317, 318, 320, 321, 322, 360}
    direct = {280, 284, 285, *range(326, 351)}
    ids |= direct
    sources = {}
    for tag in ("322", "350"):
        path = PACKAGE / "review" / "1" / f"{tag}-review-versions.tsv"
        with path.open(encoding="utf-8-sig") as f:
            for row in DictReader(f, delimiter="\t"):
                sources[int(row["id"]), tag] = row["SHA256"]
    index = {}
    for line in (PACKAGE / "index" / "documents.jsonl").read_text(encoding="utf-8").splitlines():
        item = json.loads(line)
        if re.fullmatch(r"T\d+", item["id"]):
            index[int(item["id"][1:])] = item
    manifest = {}
    for line in (PACKAGE / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
        hash_, name = line.split("  ", 1)
        manifest[name] = hash_
    rows = []
    for i in sorted(ids):
        item = index[i]
        path = PACKAGE / item["path"]
        data = path.read_bytes()
        digest = sha256(data).hexdigest()
        line_count = len(data.decode("utf-8-sig").splitlines())
        assert digest == manifest[item["path"]] == item["sha256"]
        assert len(data) == item["bytes"] and line_count == item["lines"], (i, line_count, item)
        if 326 <= i <= 350:
            assert digest == sources[i, "350"]
        rows.append([f"T{i}", "主核" if i in direct else "引文定位",
                     item["path"], line_count, len(data), digest,
                     item["source_sha256"], sources.get((i, "322"), ""),
                     sources.get((i, "350"), "")])
    old = PACKAGE / "review" / "variants" / "review322" / "332-spanning-component.md"
    old_d = old.read_bytes()
    new_d = (PACKAGE / index[332]["path"]).read_bytes()
    old_l = old_d.decode().splitlines()
    new_l = new_d.decode().splitlines()
    assert [i for i, (v, w) in enumerate(zip(old_l, new_l), 1) if v != w] == [3, 7, 40]
    assert old_l[2].replace("../../../tame/", "") == new_l[2]
    old_source = old_d.replace(b"../../../tame/", b"")
    assert sha256(old_source).hexdigest() == sources[332, "322"]
    assert sha256(old_d).hexdigest() == manifest[old.relative_to(PACKAGE).as_posix()]
    assert len(old_l) == len(new_l)
    rows.append(["T332-old", "仅版本差异", old.relative_to(PACKAGE).as_posix(),
                 len(old_l), len(old_d), sha256(old_d).hexdigest(),
                 sha256(old_source).hexdigest(), sources[332, "322"], ""])
    with (HERE / "版本索引.tsv").open("w", encoding="utf-8-sig", newline="") as f:
        output = writer(f, delimiter="\t")
        output.writerow(["编号", "用途", "包内相对路径", "行", "字节", "包内SHA256",
                         "源SHA256", "322-review冻结SHA256", "350-review冻结SHA256"])
        output.writerows(rows)
    return len(direct), len(ids), len(old_l)


if __name__ == "__main__":
    print("T340", check_repetitions())
    print("T342", check_periods())
    print("T347,T350", check_two_arrows())
    print("Package", check_package())
