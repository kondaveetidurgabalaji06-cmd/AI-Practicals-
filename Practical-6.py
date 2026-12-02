
import tkinter as tk
from tkinter import messagebox

colors = ["Red", "Green", "Blue"]

# Map regions and their neighbors
graph = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": []
}

# Store assigned colors
assigned = {}

# Check whether a color is valid
def is_consistent(region, color):

    for neighbor in graph[region]:

        if neighbor in assigned:
            if assigned[neighbor] == color:
                return False

    return True


# Backtracking algorithm
def backtracking(regions):

    # All regions colored successfully
    if len(assigned) == len(regions):
        return True

    # Select next uncolored region
    region = next(r for r in regions if r not in assigned)

    # Try available colors
    for color in colors:

        if is_consistent(region, color):

            # Assign color
            assigned[region] = color

            # Recursively solve remaining regions
            if backtracking(regions):
                return True

            # Backtrack if unsuccessful
            del assigned[region]

    return False


# Solve the problem
def solve():

    assigned.clear()

    regions = list(graph.keys())

    if backtracking(regions):

        for region in regions:
            labels[region].config(
                bg=assigned[region],
                fg="white"
            )

        result_label.config(
            text="Solution Found Successfully!",
            fg="green"
        )

    else:
        result_label.config(
            text="No Solution Found!",
            fg="red"
        )


# Reset the map
def reset():

    assigned.clear()

    for region in graph:
        labels[region].config(
            bg="white",
            fg="black"
        )

    result_label.config(
        text="Click Solve to start coloring.",
        fg="black"
    )


# -------------------------------
# GUI DESIGN
# -------------------------------

root = tk.Tk()
root.title("CSP - Map Coloring Problem")
root.geometry("650x550")
root.configure(bg="#EAF2F8")
root.resizable(False, False)

title = tk.Label(
    root,
    text="MAP COLORING USING CSP",
    font=("Arial", 20, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Backtracking Algorithm with Consistency Checking",
    font=("Arial", 11),
    bg="#EAF2F8"
)
subtitle.pack()

# Map display frame
map_frame = tk.Frame(root, bg="#EAF2F8")
map_frame.pack(pady=35)

# Region positions
positions = {
    "WA": (30, 100),
    "NT": (170, 40),
    "SA": (170, 150),
    "Q": (320, 40),
    "NSW": (320, 150),
    "V": (320, 260),
    "T": (470, 260)
}

# Create region labels
labels = {}

for region, (x, y) in positions.items():

    label = tk.Label(
        map_frame,
        text=region,
        width=10,
        height=3,
        font=("Arial", 12, "bold"),
        bg="white",
        fg="black",
        relief="solid",
        borderwidth=2
    )

    label.place(x=x, y=y)
    labels[region] = label

map_frame.config(width=590, height=330)

# Solve button
tk.Button(
    root,
    text="SOLVE MAP",
    command=solve,
    font=("Arial", 12, "bold"),
    bg="#2471A3",
    fg="white",
    width=18,
    pady=8
).pack(pady=5)

# Reset button
tk.Button(
    root,
    text="RESET",
    command=reset,
    font=("Arial", 11, "bold"),
    bg="#85929E",
    fg="white",
    width=18,
    pady=6
).pack(pady=5)

# Result
result_label = tk.Label(
    root,
    text="Click Solve to start coloring.",
    font=("Arial", 12, "bold"),
    bg="#EAF2F8"
)
result_label.pack(pady=15)

root.mainloop()
