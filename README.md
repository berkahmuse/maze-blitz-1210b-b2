# 64-Maze Blitz solver (berkahmuse-2)

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/berkahmuse-2/maze-blitz-1210b-b2/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/berkahmuse-2/maze-blitz-1210b-b2/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bounty: https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142

Padded bytearray BFS: each maze is copied into a wall-bordered flat
bytearray, visited cells are overwritten with `#`, and a list queue with a
head index expands level by level until the exit cell is reached.
A `validate()` gate checks every answer before output is written
(Manhattan lower bound and parity, bounds, boxed S/E, exact output
format) and fails hard on any violation.
Reads `/input/<id>.in`, writes `/output/<id>.out`; falls back to stdin/stdout
when `/input` is absent.
