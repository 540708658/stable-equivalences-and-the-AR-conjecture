# Checking the finite calculation of mouth intersections

[Research notes](README.md) · [Manuscripts](Manuscripts.md) · [Calculation in manuscript 2](../tex/2%20-%20Stable%20equivalences%20of%20Morita%20type%20and%20proper%20corners%20-%20Matching%20simple%20modules%20for%20tame%20algebras.tex#L11450) · [N82](records/资料/Tame-AR-连通性-20261229/82-非标量斜率作用下的管口匹配.md) · [N266](records/资料/Tame-AR-连通性-20261229/266-管状型的迹与管口交集复核.md)

Both programs were run with Python 3.14.4 and the standard library when these notes were collected. They require no input files. From the directory containing this page, run

```
python -I -B "records/资料/Tame-AR-连通性-20261229/check_tubular.py"
python -I -B "records/资料/Tame-AR-连通性-20261229/check_tubular_trace.py"
```

| Weight type | Order | Seeds in the first run | Representatives in the first run | Total before conjugation in the second run |
|---|---:|---:|---:|---:|
| (3,3,3) | 4 | 27 | 9 | 108 |
| (2,4,4) | 3 | 84 | 4 | 160 |
| (2,2,2,2) | 6 | 8 | 0 | 0 |
| (2,2,2,2) | 3 | 16 | 64 | 384 |

The last two columns count different objects. For example, in the last row the second program weights each surviving count by its conjugacy class size. The total is $16\cdot12+48\cdot4+8\cdot0=384$. These counts concern combinations satisfying the numerical tests. They do not enumerate algebras or simple-minded systems.

- [First program](records/资料/Tame-AR-连通性-20261229/check_tubular.py) and [captured output](checks/check_tubular.txt).
- [Trace calculation](records/资料/Tame-AR-连通性-20261229/check_tubular_trace.py) and [captured output](checks/check_tubular_trace.txt).

Both programs exited successfully. The totals agree with those stated in manuscript 2. The reduction to this calculation and the interpretation of its output require the mathematical argument.

### Other computational material

See [the checks for manuscript 1](records/资料/Tame-AR-独立核查-20261229/27-反例测试与可复验说明.md), [the original review instructions](records/资料/Tame-AR-Codex-2026-12-29/02_REVIEW.md) and the [review of manuscript 2](records/资料/Tame-Structure-Review-20261231/复核与修订记录.md). The other scripts accompanying the N series are [`check_alternating.py`](records/资料/Tame-AR-连通性-20261229/check_alternating.py), [`check_six_bands.py`](records/资料/Tame-AR-连通性-20261229/check_six_bands.py), [`check_three_orbits.py`](records/资料/Tame-AR-连通性-20261229/check_three_orbits.py), [`check_twisted_traces.py`](records/资料/Tame-AR-连通性-20261229/check_twisted_traces.py), [`check_two_directions.py`](records/资料/Tame-AR-连通性-20261229/check_two_directions.py). Older scripts are included with the records in which they were used. Only the two runs above were repeated in preparing this collection.
