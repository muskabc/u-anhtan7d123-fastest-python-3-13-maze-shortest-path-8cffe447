# u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/muskabc/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/muskabc/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A fast Python 3.13 maze shortest-path solver for **Fastest Python 3.13 Maze Shortest-Path Solver**. It reads the mazes in `/input/<id>.in` (one empty line between mazes) and writes one answer per maze to `/output/<id>.out`: the fewest 4-directional moves from `S` to `E`, or `-1` when the exit is unreachable.

The solver is a bidirectional, level-synchronous BFS that always expands the smaller frontier, over a wall-padded `bytearray` grid with visited cells marked in place — no distance array, no queue object, and no bounds checks in the inner loop.

## Run

```bash
python3 -P -s main.py
```

With no `/input` directory present it falls back to stdin/stdout for local testing:

```bash
printf 'SE\n' | python3 -P -s main.py
```

---

Built for [make.fun](https://make.fun/)
