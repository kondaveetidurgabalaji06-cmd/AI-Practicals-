
import tkinter as tk
from tkinter import messagebox


def logical_inference(attendance, fee_paid):
    facts = set()
    steps = []

    if attendance >= 75:
        facts.add("AttendanceRequirement")
        steps.append("Fact: AttendanceRequirement is TRUE")

    if fee_paid:
        facts.add("FeePaid")
        steps.append("Fact: FeePaid is TRUE")

    if ("AttendanceRequirement" in facts
            and "FeePaid" in facts):
        facts.add("Eligible")
        steps.append(
            "Rule 1: AttendanceRequirement AND FeePaid -> Eligible"
        )
        steps.append("Conclusion: Student is ELIGIBLE")

    if "Eligible" in facts:
        facts.add("Allowed")
        steps.append("Rule 2: Eligible -> Allowed")
        steps.append("Conclusion: Student is ALLOWED to write the exam")

    return facts, steps

def check_eligibility():
    try:
        attendance = float(attendance_entry.get())

        if attendance < 0 or attendance > 100:
            messagebox.showerror(
                "Invalid Input",
                "Attendance must be between 0 and 100."
            )
            return

        fee_paid = fee_var.get() == "Yes"

        facts, steps = logical_inference(attendance, fee_paid)

        result_box.delete("1.0", tk.END)

        result_box.insert(tk.END, "AI LOGICAL REASONING SYSTEM\n")
        result_box.insert(tk.END, "-" * 38 + "\n\n")

        result_box.insert(tk.END, "INPUT FACTS:\n")
        result_box.insert(
            tk.END, f"Attendance: {attendance}%\n"
        )
        result_box.insert(
            tk.END, f"Fee Paid: {'Yes' if fee_paid else 'No'}\n\n"
        )

        result_box.insert(tk.END, "INFERENCE PROCESS:\n")
        for step in steps:
            result_box.insert(tk.END, step + "\n")

        result_box.insert(tk.END, "\nFINAL RESULT:\n")

        if "Allowed" in facts:
            result_box.insert(
                tk.END,
                "Student is eligible and allowed to write the exam."
            )
        else:
            result_box.insert(
                tk.END,
                "Student is NOT eligible to write the exam."
            )
            if "AttendanceRequirement" not in facts:
                result_box.insert(
                    tk.END, "\nReason: Attendance is below 75%."
                )
            if "FeePaid" not in facts:
                result_box.insert(
                    tk.END, "\nReason: Examination fee is not paid."
                )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid attendance percentage."
        )


def clear_fields():
    attendance_entry.delete(0, tk.END)
    fee_var.set("Yes")
    result_box.delete("1.0", tk.END)


# -------------------------------
# Main GUI Window
# -------------------------------

root = tk.Tk()
root.title("AI Logical Reasoning System")
root.geometry("650x600")
root.configure(bg="#eef2f3")

title = tk.Label(
    root,
    text="Student Exam Eligibility System",
    font=("Arial", 18, "bold"),
    bg="#eef2f3",
    fg="#17365d"
)
title.pack(pady=15)

input_frame = tk.Frame(root, bg="#eef2f3")
input_frame.pack(pady=10)

tk.Label(
    input_frame,
    text="Attendance Percentage:",
    font=("Arial", 12),
    bg="#eef2f3"
).grid(row=0, column=0, padx=10, pady=10, sticky="w")

attendance_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    width=15
)
attendance_entry.grid(row=0, column=1, padx=10, pady=10)

tk.Label(
    input_frame,
    text="Examination Fee Paid:",
    font=("Arial", 12),
    bg="#eef2f3"
).grid(row=1, column=0, padx=10, pady=10, sticky="w")

fee_var = tk.StringVar(value="Yes")

fee_menu = tk.OptionMenu(
    input_frame,
    fee_var,
    "Yes",
    "No"
)
fee_menu.config(font=("Arial", 11), width=10)
fee_menu.grid(row=1, column=1, padx=10, pady=10)

button_frame = tk.Frame(root, bg="#eef2f3")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Run Logical Inference",
    command=check_eligibility,
    font=("Arial", 11, "bold"),
    bg="#2874a6",
    fg="white",
    padx=10,
    pady=6
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields,
    font=("Arial", 11, "bold"),
    bg="#777777",
    fg="white",
    padx=15,
    pady=6
).grid(row=0, column=1, padx=10)

tk.Label(
    root,
    text="Inference Results:",
    font=("Arial", 13, "bold"),
    bg="#eef2f3"
).pack(pady=8)

result_box = tk.Text(
    root,
    height=17,
    width=72,
    font=("Consolas", 10),
    wrap=tk.WORD
)
result_box.pack(padx=15, pady=5)

root.mainloop()
