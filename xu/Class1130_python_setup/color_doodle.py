"""A small interactive line-drawing program made with Tkinter."""

import tkinter as tk

# Tkinter creates a window and the things inside that window.
window = tk.Tk()
window.title("Color Doodle")
window.geometry("640x520")

# The colors are stored in a list. The index tells us which color is active.
colors = ["tomato", "royalblue", "gold", "forestgreen", "orchid"]
color_index = [0]

message = tk.Label(window, text="Click and drag in the white space to draw lines.")
message.pack(pady=8)

# A Canvas is a blank area where the program can draw shapes and lines.
canvas = tk.Canvas(window, width=600, height=390, background="white")
canvas.pack()

# Remember the last mouse position so each new line starts where the previous one ended.
last_position = [-1, -1]


def next_color():
    """Move to the next color in the list."""
    color_index[0] = (color_index[0] + 1) % len(colors)
    message.config(text="Current color: " + colors[color_index[0]] + ". Click and drag to draw.")


def clear_picture():
    """Remove every line from the canvas."""
    canvas.delete("all")


def start_line(event):
    """Remember where the mouse button was pressed."""
    last_position[0] = event.x
    last_position[1] = event.y


def draw_line(event):
    """Draw from the previous mouse position to the current one."""
    old_x = last_position[0]
    old_y = last_position[1]

    # Tkinter sends the current mouse location in an event object as x and y numbers.
    canvas.create_line(
        old_x, old_y, event.x, event.y,
        fill=colors[color_index[0]], width=6, capstyle=tk.ROUND, smooth=True
    )

    # Save the current point so the next short line joins this one.
    last_position[0] = event.x
    last_position[1] = event.y


def stop_line(event):
    """Forget the previous point when the mouse button is released."""
    last_position[0] = -1
    last_position[1] = -1


# A button calls a function when clicked.
color_button = tk.Button(window, text="Next color", command=next_color)
color_button.pack(side="left", padx=20, pady=10)
clear_button = tk.Button(window, text="Clear picture", command=clear_picture)
clear_button.pack(side="right", padx=20, pady=10)

# These mouse bindings start, continue, and stop a drawn line.
canvas.bind("<Button-1>", start_line)
canvas.bind("<B1-Motion>", draw_line)
canvas.bind("<ButtonRelease-1>", stop_line)

# Keep the window open and let Tkinter respond to mouse and button events.
window.mainloop()
