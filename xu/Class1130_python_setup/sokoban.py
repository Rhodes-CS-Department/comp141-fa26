"""A Sokoban game that loads a level from a text file."""

import random
import sys
import tkinter as tk


def load_levels(filename):
    """Read all boards from a file whose levels start with a semicolon label."""
    file = open(filename, "r")
    levels = []
    current_rows = []
    current_label = ""

    for line in file:
        # Remove the line ending but keep any spaces that belong to the board.
        line = line.rstrip("\r\n")

        if line.startswith(";"):
            if len(current_rows) > 0:
                levels.append([current_label, current_rows])
            current_label = line[1:].strip()
            current_rows = []
        elif line.strip() != "":
            current_rows.append(line)

    if len(current_rows) > 0:
        levels.append([current_label, current_rows])

    file.close()
    return levels


# The level file is part of this lesson folder. With no command arguments,
# the game chooses a random level from it.
levels_filename = "levels.txt"
requested_level = ""

if len(sys.argv) == 2:
    if sys.argv[1].startswith("@"):
        levels_filename = sys.argv[1][1:]
    else:
        print("Use: python sokoban.py [@levels.txt [level_number]]")
        sys.exit()
elif len(sys.argv) == 3:
    if sys.argv[1].startswith("@"):
        levels_filename = sys.argv[1][1:]
        requested_level = sys.argv[2]
    else:
        print("Use: python sokoban.py [@levels.txt [level_number]]")
        sys.exit()
elif len(sys.argv) > 3:
    print("Use: python sokoban.py [@levels.txt [level_number]]")
    sys.exit()

try:
    levels = load_levels(levels_filename)
except FileNotFoundError:
    print("Could not find the level file:", levels_filename)
    sys.exit()

if len(levels) == 0:
    print("The level file does not contain any boards.")
    sys.exit()

if requested_level == "":
    # No level number was given, so pick a random board.
    level_index = random.randrange(len(levels))
else:
    try:
        level_index = int(requested_level)
    except ValueError:
        print("The level number must be an integer from 0 to", len(levels) - 1)
        sys.exit()

    if level_index < 0 or level_index >= len(levels):
        print("The level number must be from 0 to", len(levels) - 1)
        sys.exit()

level_label = levels[level_index][0]
level_rows = levels[level_index][1]

# Turn the symbols in a text level into a board and lists of positions.
board = []
player = []
boxes = []
goals = []

for row_number in range(len(level_rows)):
    board_row = []
    for column in range(len(level_rows[row_number])):
        symbol = level_rows[row_number][column]

        if symbol == "#":
            board_row.append("#")
        else:
            board_row.append(" ")

        if symbol == "@" or symbol == "+":
            player = [column, row_number]
        if symbol == "$" or symbol == "*":
            boxes.append([column, row_number])
        if symbol == "." or symbol == "+" or symbol == "*":
            goals.append((column, row_number))

    board.append(board_row)

# Coordinates are stored as [column, row].
tile_size = 48
board_height = len(board)
board_width = len(board[0])

window = tk.Tk()
window.title("Sokoban: Level " + level_label)
window.resizable(False, False)
status = tk.Label(
    window,
    text="Level " + level_label + ". Move with WASD or arrow keys. Push boxes onto targets."
)
status.pack(pady=8)
canvas = tk.Canvas(
    window,
    width=board_width * tile_size,
    height=board_height * tile_size,
    background="white"
)
canvas.pack()


def draw_board():
    """Draw the walls, floor, targets, boxes, and player."""
    canvas.delete("all")

    for row in range(len(board)):
        for column in range(len(board[row])):
            left = column * tile_size
            top = row * tile_size
            right = left + tile_size
            bottom = top + tile_size

            if board[row][column] == "#":
                color = "#334155"
            else:
                color = "#e2e8f0"
            canvas.create_rectangle(left, top, right, bottom, fill=color, outline="white")

            if (column, row) in goals:
                canvas.create_oval(left + 14, top + 14, right - 14, bottom - 14,
                                   fill="#facc15", outline="")

            for box in boxes:
                if box == [column, row]:
                    # A green box shows that it is resting on a target.
                    if (column, row) in goals:
                        box_color = "#16a34a"
                    else:
                        box_color = "#b45309"
                    canvas.create_rectangle(left + 7, top + 7, right - 7, bottom - 7,
                                            fill=box_color, outline="#78350f", width=3)

            if player == [column, row]:
                canvas.create_oval(left + 8, top + 8, right - 8, bottom - 8,
                                   fill="#2563eb", outline="#1e3a8a", width=3)


def move_player(event):
    """Move one tile, pushing a box only when its next tile is empty."""
    key = event.keysym

    if key == "w" or key == "Up":
        change_x = 0
        change_y = -1
    elif key == "s" or key == "Down":
        change_x = 0
        change_y = 1
    elif key == "a" or key == "Left":
        change_x = -1
        change_y = 0
    elif key == "d" or key == "Right":
        change_x = 1
        change_y = 0
    else:
        return

    next_column = player[0] + change_x
    next_row = player[1] + change_y

    # Ignore moves that would leave the board or enter a wall.
    if next_row < 0 or next_row >= len(board):
        return
    if next_column < 0 or next_column >= len(board[next_row]):
        return
    if board[next_row][next_column] == "#":
        return

    # Check whether a box is in the tile we want to enter.
    box_index = -1
    for index in range(len(boxes)):
        if boxes[index] == [next_column, next_row]:
            box_index = index

    if box_index != -1:
        box_column = next_column + change_x
        box_row = next_row + change_y

        # A box cannot be pushed outside the board, into a wall, or into another box.
        if box_row < 0 or box_row >= len(board):
            return
        if box_column < 0 or box_column >= len(board[box_row]):
            return
        if board[box_row][box_column] == "#":
            return
        for box in boxes:
            if box == [box_column, box_row]:
                return

        # Move the box one tile, then let the player take its old tile.
        boxes[box_index] = [box_column, box_row]

    player[0] = next_column
    player[1] = next_row
    draw_board()

    # The puzzle is solved when every box sits on a goal.
    solved = True
    for box in boxes:
        if (box[0], box[1]) not in goals:
            solved = False
    if solved:
        status.config(text="Puzzle solved! Press the window close button to finish.")


# Tkinter sends keyboard events to this function while the game window is open.
window.bind_all("<KeyPress>", move_player)
draw_board()
window.mainloop()
