# 64-Maze Blitz solver (berkahmuse-2)

Padded bytearray BFS: each maze is copied into a wall-bordered flat
bytearray, visited cells are overwritten with `#`, and a list queue with a
head index expands level by level until the exit cell is reached.
Reads `/input/<id>.in`, writes `/output/<id>.out`; falls back to stdin/stdout
when `/input` is absent.
