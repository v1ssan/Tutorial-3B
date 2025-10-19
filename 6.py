"""
Write a function `print_board(board)` that prints a Tic-Tac-Toe grid
showing only column separators.

The board is a 3x3 list of lists that may contain:
'X', 'O', or ' ' (a space for empty).

Example:
board = [
    ['X', 'O', ' '],
    [' ', 'X', 'O'],
    ['O', ' ', 'X']
]
print_board(board)

Output:
X | O |  
  | X | O
O |   | X

Hints:
- Use a loop to go through each row.
- Use ' | '.join(row) to create each line.
"""