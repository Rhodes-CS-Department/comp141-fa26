# Author: FILL IN
# Class: COMP 141
# Project: Memory
# Pledge: FILL IN
# Description: FILL IN

import random
from cs1.graphics import *
# clear_output() erases everything the current cell has printed so far.
from IPython.display import clear_output


# ---------------------------------------------------------------------------
# These functions are written for you. You don't need to change them.
# ---------------------------------------------------------------------------

# Creates a new 2d list with the given number of rows and columns, where every
# item is value, and returns it.
# Example: make_2d_list(2, 3, False) returns
#   [[False, False, False],
#    [False, False, False]]
def make_2d_list(rows, cols, value):
    grid = []
    for row in range(0, rows):
        grid.append([value] * cols)
    return grid


# Creates a new 2d list of shuffled cards with the given number of rows and
# columns, and returns it. Every letter appears on exactly two cards.
# rows * cols must be an even number, and no more than 52.
# Example: deal_cards(2, 3) might return
#   [["C", "A", "B"],
#    ["B", "C", "A"]]
def deal_cards(rows, cols):
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    deck = []
    for idx in range(0, rows * cols // 2):
        deck.append(letters[idx])
        deck.append(letters[idx])
    random.shuffle(deck)

    cards = make_2d_list(rows, cols, "")
    next_card = 0
    for row in range(0, rows):
        for col in range(0, cols):
            cards[row][col] = deck[next_card]
            next_card = next_card + 1
    return cards


# Draws a message in the 50-pixel strip under the cards, erasing any old message.
# Narrow boards get smaller text, so the message still fits.
def draw_message(message):
    width = get_canvas().width
    top = get_canvas().height - 50
    set_color("white")
    draw_filled_rect(0, top, width, 50)
    set_color("black")
    text_size = 20
    if width < 400:
        text_size = width // 18
    draw_string(message, width // 2, top + 33, text_size)


# ---------------------------------------------------------------------------
# Part A: Playing in text
# ---------------------------------------------------------------------------

# Prints the board, one row of cards per line. A card that is face up shows
# its letter, and a card that is face down shows a "?". Every letter and "?"
# is followed by a space.
# cards: a 2d list of letters, one for each card.
# face_up: a 2d list of True/False values, the same size as cards.
#   face_up[row][col] is True if the card at row, col is face up.
# Doesn't change cards or face_up, and doesn't return anything.
# Example: if cards is
#   [["A", "B", "A"],
#    ["C", "B", "C"]]
# and face_up is
#   [[True, False, True],
#    [False, False, False]]
# then print_board(cards, face_up) prints
#   A ? A
#   ? ? ?
# Hint: print("?", end=" ") prints a "?" and a space, and doesn't go to a new line.
def print_board(cards, face_up):
    pass # remove this line (including the "pass") when you start to write this function.


# Returns True if the player is allowed to pick the card at row, col, and
# False otherwise. The player is allowed to pick a card when all three of
# these are true:
#   - row is a valid row index: 0 up to the number of rows minus 1.
#   - col is a valid column index: 0 up to the number of columns minus 1.
#   - The card at row, col is face down.
# (The player might type a number that's too big or too small, or click
# below the cards.)
# Doesn't change face_up.
# Example: if face_up is
#   [[True, False, False],
#    [False, False, False]]
# then
#   is_valid_pick(face_up, 0, 1) returns True
#   is_valid_pick(face_up, 0, 0) returns False (that card is face up)
#   is_valid_pick(face_up, 2, 0) returns False (there's no row 2)
def is_valid_pick(face_up, row, col):
    pass # remove this line (including the "pass") when you start to write this function.


# Returns True if every card is face up (which means the game is over), and
# False otherwise.
# Doesn't change face_up.
# Examples: if face_up is
#   [[True, True],
#    [True, True]]
# then all_face_up(face_up) returns True. If face_up is
#   [[True, True],
#    [True, False]]
# then all_face_up(face_up) returns False.
def all_face_up(face_up):
    pass # remove this line (including the "pass") when you start to write this function.


# Returns the number of pairs the player has found so far. Every card that is
# face up between turns is part of a pair the player has found.
# Doesn't change face_up.
# Example: if face_up is
#   [[True, False, True],
#    [False, True, True]]
# then count_pairs(face_up) returns 2.
def count_pairs(face_up):
    pass # remove this line (including the "pass") when you start to write this function.


# Plays a game of Memory with the given number of rows and columns, where the
# player types in the row and column of each card they pick.
# For now, the game always lasts 10 turns. You'll finish it in Step 5 of the
# notebook.
def play_text(rows, cols):
    cards = deal_cards(rows, cols)
    face_up = make_2d_list(rows, cols, False)

    clear_output()
    print_board(cards, face_up)
    for turn in range(0, 10, 1):
        # Pick the first card.
        print("Valid rows are 0 to", rows - 1, "and valid columns are 0 to", cols - 1)
        row1 = int(input("First card's row: "))
        col1 = int(input("First card's column: "))
        # Write code here to turn the first card face up. Then erase the
        # screen with clear_output() and print the board again.

        # Pick the second card.
        print("Valid rows are 0 to", rows - 1, "and valid columns are 0 to", cols - 1)
        row2 = int(input("Second card's row: "))
        col2 = int(input("Second card's column: "))
        # Write code here to turn the second card face up. Then erase the
        # screen with clear_output() and print the board again.

        # Write code here for when the two cards don't match. Wait for the player
        # to press Enter, then turn both cards face down, erase the screen, and
        # print the board again.
        #
        # Hints and notes: this line waits until the player presses Enter (you
        # can change the message):
        #   input("No match. Press Enter to turn them back over.")


# ---------------------------------------------------------------------------
# Part B: Graphics
# ---------------------------------------------------------------------------

# Draws all the cards on the canvas. Each card is a rectangle with a black
# border. A card that is face up is white, with its letter in the middle in
# black. A card that is face down is gray, with no letter.
# Doesn't change cards or face_up, and doesn't return anything.
# Hints and notes: Each card is 100 by 100 pixels. To draw a rectangle with a
# border, draw a filled rectangle with draw_filled_rect, and then draw a black
# rectangle in the same place with draw_rect. To put a letter in the middle of
# a card, draw it with a text size of 50, 50 pixels to the right of the card's
# left side and 66 pixels below its top.
def draw_board(cards, face_up):
    pass # remove this line (including the "pass") when you start to write this function.


# Plays a game of Memory on the canvas. The player picks the size of the board,
# and then clicks on each card they pick.
# The first part of main is written for you.
def main():
    print("Rows and columns can be 2 to 6, and at least one has to be even.")
    rows = int(input("How many rows? "))
    cols = int(input("How many columns? "))
    cards = deal_cards(rows, cols)
    face_up = make_2d_list(rows, cols, False)

    # Each card is 100 by 100 pixels, with a 50-pixel strip under the cards for messages.
    open_canvas(cols * 100, rows * 100 + 50)
    draw_board(cards, face_up)
    draw_message("Click a card.")

    # Write the rest of the game here. It works like play_text, except that the
    # player clicks on each card instead of typing its row and column.
    #
    # Algorithm:  (You can remove all these comments when you're done.)
    # Keep playing turns until every card is face up, and count the turns.
    # In each turn:
    #   Wait for a click on a card that can be picked, and turn that card face up.
    #   Redraw the board, and draw a message telling the player to pick another card.
    #
    #   Do the same for the second card, and then redraw the board.
    #
    #   If the cards match, draw a message that says so.
    #   If they don't, draw a message that says so and tells the player to click
    #   to continue. Then wait for a click, turn both cards face down, redraw the
    #   board, and draw a message telling the player to pick a card.
    #
    # When every card is face up, draw a message with the number of turns.
    #
    # Hints and notes: draw_message erases the old message and draws the new one
    # under the cards. You can word the messages however you like, but keep each
    # one to about 40 characters so it fits. A click at (250, 120) is on the card
    # in row 1, column 2.


main()
