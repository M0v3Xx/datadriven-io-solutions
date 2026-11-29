"""
--------------------------------------------------------------------------------
Task: The Infection Spread (Asked in: Sigmoid)
Platform: DataDriven.io
Difficulty: Hard
Concepts: 2D Arrays (Matrices), Grid Simulation, While Loops, enumerate(), List Copying

Business Logic / Problem Statement:
You're given grid, a produce crate laid out as rows of cells. Each cell is empty
(0), holds a fresh item (1), or holds a spoiled item (2). Every minute, each
spoiled item spoils the fresh items directly above, below, left and right of it,
and all of them spread at the same time. An item that spoils during a minute
starts spreading the next minute. Return the number of minutes until no fresh
item is left, 0 if nothing was fresh to begin with, or -1 if some fresh item
can never spoil.

Examples:
- Input: grid = [[2,1,1],[1,1,0],[0,1,1]] -> Output: 4
- Input: grid = [[2,1,1],[0,1,1],[1,0,1]] -> Output: -1
--------------------------------------------------------------------------------
"""

# Simulating minute-by-minute grid propagation until no new cells can be spoiled
def oranges_rotting(grid):
  new_grid = []
  indxs = []
  steps = 0
  indexes_one_b = []
  for number_r, row in enumerate(grid):
    for number_1, number in enumerate(row):
      if number == 1:
        indexes_one_b.append([number_r, number_1])
  if not indexes_one_b:
    return 0

  while True:
    new_grid = [row[:] for row in grid]
    for number_r, row in enumerate(grid):
      for number_1, number in enumerate(row):
        if number == 2:
          indxs.append([number_r, number_1])
    for r, c in indxs:
      if c + 1 < len(grid[0]) and grid[r][c + 1] == 1:
        grid[r][c + 1] = 2
      if c - 1 >= 0 and grid[r][c - 1] == 1:
        grid[r][c - 1] = 2
      if r - 1 >= 0 and grid[r - 1][c] == 1:
        grid[r - 1][c] = 2
      if r + 1 < len(grid) and grid[r + 1][c] == 1:
        grid[r + 1][c] = 2
    if new_grid == grid:
      break
    steps += 1

  indexes_one = []
  for number_r, row in enumerate(grid):
    for number_1, number in enumerate(row):
      if number == 1:
        indexes_one.append([number_r, number_1])
  if indexes_one:
    return -1
  return steps
