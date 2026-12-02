
import tkinter as tk
from tkinter import messagebox

ROWS = 5
COLS = 5

START = (4, 0)
GOAL = (0, 4)

OBSTACLES = {
    (1, 1),
    (1, 3),
    (2, 3),
    (3, 1)
}

ACTIONS = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1)
}

GAMMA = 0.9
THETA = 0.001

STEP_REWARD = -1
GOAL_REWARD = 100
OBSTACLE_REWARD = -10

# State values
V = {}

# Optimal policy
policy = {}


def initialize():

    global V, policy

    V = {}
    policy = {}

    for r in range(ROWS):
        for c in range(COLS):

            state = (r, c)

            if state not in OBSTACLES:
                V[state] = 0

    V[GOAL] = 0


def get_next_state(state, action):

    r, c = state

    dr, dc = ACTIONS[action]

    nr = r + dr
    nc = c + dc

    if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS:
        return state, OBSTACLE_REWARD

    if (nr, nc) in OBSTACLES:
        return state, OBSTACLE_REWARD

    if (nr, nc) == GOAL:
        return GOAL, GOAL_REWARD

    return (nr, nc), STEP_REWARD


def value_iteration():

    global V, policy

    initialize()

    iterations = 0

    while True:

        delta = 0

        new_values = V.copy()

        for state in V:

            if state == GOAL:
                continue

            action_values = []

            for action in ACTIONS:

                next_state, reward = get_next_state(
                    state, action
                )

                value = reward + GAMMA * V[next_state]

                action_values.append(value)

            best_value = max(action_values)

            new_values[state] = best_value

            delta = max(
                delta,
                abs(V[state] - best_value)
            )

        V = new_values

        iterations += 1

        if delta < THETA:
            break

    for state in V:

        if state == GOAL:
            continue

        best_action = None
        best_value = float("-inf")

        for action in ACTIONS:

            next_state, reward = get_next_state(
                state, action
            )

            value = reward + GAMMA * V[next_state]

            if value > best_value:
                best_value = value
                best_action = action

        policy[state] = best_action

    return iterations


def draw_grid():

    canvas.delete("all")

    cell_width = 100
    cell_height = 85

    arrows = {
        "UP": "↑",
        "DOWN": "↓",
        "LEFT": "←",
        "RIGHT": "→"
    }

    for r in range(ROWS):

        for c in range(COLS):

            x1 = c * cell_width
            y1 = r * cell_height

            x2 = x1 + cell_width
            y2 = y1 + cell_height

            state = (r, c)

            color = "white"
            text = ""
          
            if state == START:
                color = "#3498DB"
                text = "START\nS"

    
            elif state == GOAL:
                color = "#2ECC71"
                text = "GOAL\n+100"

            elif state in OBSTACLES:
                color = "#E74C3C"
                text = "WALL"

  
            else:
                color = "#D6EAF8"

                if state in policy:

                    direction = policy[state]

                    text = (
                        arrows[direction]
                        + "\n"
                        + f"{V[state]:.1f}"
                    )

            canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline="black",
                width=2
            )

            canvas.create_text(
                (x1 + x2) / 2,
                (y1 + y2) / 2,
                text=text,
                font=("Arial", 15, "bold"),
                fill="white" if state in {
                    START, GOAL
                } or state in OBSTACLES else "black"
            )


def solve():

    iterations = value_iteration()

    draw_grid()

    result_label.config(
        text=(
            "Optimal Policy Found Successfully!\n"
            f"Value Iteration: {iterations} iterations"
        ),
        fg="green"
    )


def reset():

    initialize()

    draw_grid()

    result_label.config(
        text="Grid reset. Click SOLVE to find the optimal policy.",
        fg="black"
    )


root = tk.Tk()

root.title("AI - Value Iteration Grid World")

root.geometry("650x650")

root.configure(bg="#EAF2F8")

root.resizable(False, False)


# Heading
tk.Label(
    root,
    text="VALUE ITERATION - GRID WORLD",
    font=("Arial", 18, "bold"),
    bg="#EAF2F8",
    fg="#154360"
).pack(pady=15)


tk.Label(
    root,
    text="Reinforcement Learning using MDP",
    font=("Arial", 11),
    bg="#EAF2F8"
).pack()


canvas = tk.Canvas(
    root,
    width=500,
    height=425,
    bg="white"
)

canvas.pack(pady=15)


tk.Button(
    root,
    text="SOLVE GRID WORLD",
    command=solve,
    font=("Arial", 12, "bold"),
    bg="#2471A3",
    fg="white",
    width=22,
    pady=8
).pack(pady=5)


tk.Button(
    root,
    text="RESET",
    command=reset,
    font=("Arial", 11, "bold"),
    bg="#85929E",
    fg="white",
    width=22,
    pady=6
).pack(pady=5)


result_label = tk.Label(
    root,
    text="Click SOLVE to find the optimal policy.",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8"
)

result_label.pack(pady=10)


tk.Label(
    root,
    text="Blue = Start | Green = Goal | Red = Obstacle",
    font=("Arial", 10),
    bg="#EAF2F8"
).pack()


initialize()
draw_grid()

root.mainloop()
