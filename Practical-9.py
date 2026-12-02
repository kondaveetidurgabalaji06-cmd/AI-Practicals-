
import tkinter as tk
from tkinter import messagebox

blocks = ["A", "B", "C"]

initial_state = {
    "OnTable(A)",
    "OnTable(B)",
    "OnTable(C)",
    "Clear(A)",
    "Clear(B)",
    "Clear(C)",
    "HandEmpty"
}

goal_state = {
    "OnTable(A)",
    "On(B,A)",
    "On(C,B)"
}

state = set(initial_state)

plan = []

def pickup(x):

    pre = {
        f"OnTable({x})",
        f"Clear({x})",
        "HandEmpty"
    }

    add = {
        f"Holding({x})"
    }

    delete = {
        f"OnTable({x})",
        f"Clear({x})",
        "HandEmpty"
    }

    return pre, add, delete


def putdown(x):

    pre = {
        f"Holding({x})"
    }

    add = {
        f"OnTable({x})",
        f"Clear({x})",
        "HandEmpty"
    }

    delete = {
        f"Holding({x})"
    }

    return pre, add, delete


def stack(x, y):

    pre = {
        f"Holding({x})",
        f"Clear({y})"
    }

    add = {
        f"On({x},{y})",
        f"Clear({x})",
        "HandEmpty"
    }

    delete = {
        f"Holding({x})",
        f"Clear({y})"
    }

    return pre, add, delete


def unstack(x, y):

    pre = {
        f"On({x},{y})",
        f"Clear({x})",
        "HandEmpty"
    }

    add = {
        f"Holding({x})",
        f"Clear({y})"
    }

    delete = {
        f"On({x},{y})",
        f"Clear({x})",
        "HandEmpty"
    }

    return pre, add, delete


def apply_action(name, action):

    pre, add, delete = action

    if pre.issubset(state):

        state.difference_update(delete)
        state.update(add)

        plan.append(name)

        return True

    return False


def solve():

    global state, plan

    state = set(initial_state)
    plan = []

    goal_stack = list(reversed([
        "OnTable(A)",
        "On(B,A)",
        "On(C,B)"
    ]))

    while goal_stack:

        goal = goal_stack.pop()

        if goal in state:
            continue


        if goal == "OnTable(A)":

            if f"Holding(A)" in state:
                apply_action("PUTDOWN(A)", putdown("A"))


        elif goal == "On(B,A)":

            if "Holding(B)" not in state:

                if "OnTable(B)" in state:
                    apply_action("PICKUP(B)", pickup("B"))

                elif "On(B,C)" in state:
                    apply_action("UNSTACK(B,C)", unstack("B", "C"))

            if "Holding(B)" in state:
                if "Clear(A)" in state:
                    apply_action("STACK(B,A)", stack("B", "A"))


        elif goal == "On(C,B)":

            if "Holding(C)" not in state:

                if "OnTable(C)" in state:
                    apply_action("PICKUP(C)", pickup("C"))

                elif "On(C,A)" in state:
                    apply_action("UNSTACK(C,A)", unstack("C", "A"))

            if "Holding(C)" in state:
                if "Clear(B)" in state:
                    apply_action("STACK(C,B)", stack("C", "B"))

    return goal_state.issubset(state)


def draw_blocks():

    canvas.delete("all")

    canvas.create_rectangle(
        40, 340, 550, 360,
        fill="#795548"
    )

    table_blocks = []

    for b in blocks:
        if f"OnTable({b})" in state:
            table_blocks.append(b)

    towers = []

    for b in table_blocks:
        tower = [b]

        current = b

        while True:
            next_block = None

            for x in blocks:
                if f"On({x},{current})" in state:
                    next_block = x
                    break

            if next_block is None:
                break

            tower.append(next_block)
            current = next_block

        towers.append(tower)

    x_positions = [130, 295, 460]

    for i, tower in enumerate(towers):

        x = x_positions[i]

        for j, block in enumerate(tower):

            y = 315 - j * 65

            canvas.create_rectangle(
                x - 45, y - 55,
                x + 45, y,
                fill=["#E74C3C", "#3498DB", "#2ECC71"][
                    blocks.index(block)
                ],
                outline="black",
                width=2
            )

            canvas.create_text(
                x, y - 28,
                text=block,
                font=("Arial", 18, "bold"),
                fill="white"
            )


def run_planner():

    success = solve()

    if success:

        draw_blocks()

        output.delete("1.0", tk.END)

        output.insert(
            tk.END,
            "GOAL ACHIEVED SUCCESSFULLY!\n\n"
        )

        output.insert(
            tk.END,
            "PLANNED ACTIONS:\n"
        )

        for i, action in enumerate(plan, 1):

            output.insert(
                tk.END,
                f"{i}. {action}\n"
            )

        output.insert(
            tk.END,
            "\nFINAL STATE:\n"
        )

        for item in sorted(state):
            output.insert(tk.END, item + "\n")

    else:

        messagebox.showerror(
            "Planning Error",
            "Unable to achieve the goal."
        )


def reset():

    global state, plan

    state = set(initial_state)
    plan = []

    draw_blocks()

    output.delete("1.0", tk.END)

    output.insert(
        tk.END,
        "Initial state restored.\n"
        "Click SOLVE to start planning."
    )


root = tk.Tk()

root.title("AI Blocks World - STRIPS Planning")

root.geometry("650x680")

root.configure(bg="#EAF2F8")

title = tk.Label(
    root,
    text="BLOCKS WORLD PLANNING",
    font=("Arial", 20, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)

title.pack(pady=15)

subtitle = tk.Label(
    root,
    text="STRIPS and Goal-Stack Planning",
    font=("Arial", 12),
    bg="#EAF2F8"
)

subtitle.pack()

canvas = tk.Canvas(
    root,
    width=590,
    height=380,
    bg="white"
)

canvas.pack(pady=15)

draw_blocks()

tk.Button(
    root,
    text="SOLVE PROBLEM",
    command=run_planner,
    font=("Arial", 12, "bold"),
    bg="#2471A3",
    fg="white",
    width=20,
    pady=8
).pack(pady=5)

tk.Button(
    root,
    text="RESET",
    command=reset,
    font=("Arial", 11, "bold"),
    bg="#85929E",
    fg="white",
    width=20,
    pady=6
).pack(pady=5)

output = tk.Text(
    root,
    width=65,
    height=9,
    font=("Consolas", 10)
)

output.pack(pady=10)

output.insert(
    tk.END,
    "Initial state loaded.\n"
    "Click SOLVE to start planning."
)

root.mainloop()
