# Dots and Boxes Game - Console Version
# Author: Your Name
# Simple 5x5 grid

# Grid size (number of dots per row/column)
SIZE = 5

# Create horizontal and vertical line states
# Horizontal lines: SIZE-1 x SIZE
# Vertical lines: SIZE x SIZE-1
horizontal = [[False for _ in range(SIZE - 1)] for _ in range(SIZE)]
vertical = [[False for _ in range(SIZE)] for _ in range(SIZE - 1)]

# Boxes ownership (who completed them)
boxes = [[None for _ in range(SIZE - 1)] for _ in range(SIZE - 1)]

players = ["Player 1", "Player 2"]
scores = [0, 0]
turn = 0  # current player index

def print_board():
    for r in range(SIZE):
        # Print horizontal lines
        for c in range(SIZE - 1):
            print("•", end="")
            print("——" if horizontal[r][c] else "  ", end="")
        print("•")
        if r < SIZE - 1:
            # Print vertical lines + box owners
            for c in range(SIZE):
                print("| " if vertical[r][c] else "  ", end="")
                if c < SIZE - 1:
                    owner = boxes[r][c]
                    if owner is None:
                        print(" ", end="")
                    elif owner == 0:
                        print("1", end="")
                    else:
                        print("2", end="")
            print()

def check_completed_box():
    completed = 0
    for r in range(SIZE - 1):
        for c in range(SIZE - 1):
            if boxes[r][c] is None:
                if horizontal[r][c] and horizontal[r + 1][c] and vertical[r][c] and vertical[r][c + 1]:
                    boxes[r][c] = turn
                    scores[turn] += 1
                    completed += 1
    return completed

def is_game_over():
    for r in range(SIZE - 1):
        for c in range(SIZE - 1):
            if boxes[r][c] is None:
                return False
    return True

print("=== Dots and Boxes ===")
print("Grid size:", SIZE, "x", SIZE)
print("Players take turns adding lines.")
print("Use format: H/V row col (Example: H 1 2 means horizontal line at row 1 col 2)")
print_board()

while not is_game_over():
    print("\n", players[turn], "turn:")
    move = input("Enter move (H/V row col): ").split()
    if len(move) != 3:
        print("Invalid input! Try again.")
        continue
    line_type, r, c = move
    try:
        r, c = int(r) - 1, int(c) - 1
    except:
        print("Invalid coordinates!")
        continue

    if line_type.upper() == "H":
        if 0 <= r < SIZE and 0 <= c < SIZE - 1 and not horizontal[r][c]:
            horizontal[r][c] = True
        else:
            print("Invalid or used line!")
            continue
    elif line_type.upper() == "V":
        if 0 <= r < SIZE - 1 and 0 <= c < SIZE and not vertical[r][c]:
            vertical[r][c] = True
        else:
            print("Invalid or used line!")
            continue
    else:
        print("Invalid line type! Use H or V.")
        continue

    completed = check_completed_box()
    print_board()

    if completed == 0:
        turn = 1 - turn  # switch turn
    else:
        print(players[turn], "completed", completed, "box(es)!")

# Game over
print("\n=== GAME OVER ===")
print("Scores:")
for i in range(2):
    print(players[i], ":", scores[i])
if scores[0] > scores[1]:
    print(players[0], "wins!")
elif scores[1] > scores[0]:
    print(players[1], "wins!")
else:
    print("It's a draw!")
