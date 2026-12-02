
import tkinter as tk
from tkinter import messagebox

def diagnose():
    fever = fever_var.get()
    cough = cough_var.get()
    headache = headache_var.get()
    sneezing = sneezing_var.get()
    sore_throat = throat_var.get()
    body_pain = pain_var.get()

    result = "No specific condition identified."
    advice = "Please consult a healthcare professional if symptoms continue."
  
    if sneezing == 1 and cough == 1 and fever == 0:
        result = "Possible Common Cold"
        advice = "Rest, drink enough fluids and monitor your symptoms."

    elif fever == 1 and body_pain == 1 and headache == 1:
        result = "Possible Flu-like Illness"
        advice = "Take rest, drink fluids and consult a doctor."

    elif sore_throat == 1 and fever == 1:
        result = "Possible Throat Infection"
        advice = "Consult a healthcare professional for evaluation."

    elif sneezing == 1 and fever == 0 and cough == 0:
        result = "Possible Allergy"
        advice = "Avoid dust and other possible allergens."

    elif headache == 1 and fever == 0 and body_pain == 0:
        result = "Possible Headache"
        advice = "Rest, drink water and monitor the symptoms."

    elif cough == 1 and fever == 0:
        result = "Possible Mild Respiratory Irritation"
        advice = "Stay hydrated and seek medical advice if it persists."

    output_label.config(
        text=f"DIAGNOSIS:\n{result}\n\nADVISORY:\n{advice}",
        fg="#1565C0"
    )


def reset():
    fever_var.set(0)
    cough_var.set(0)
    headache_var.set(0)
    sneezing_var.set(0)
    throat_var.set(0)
    pain_var.set(0)
    output_label.config(
        text="Select symptoms and click Diagnose.",
        fg="#333333"
    )

root = tk.Tk()
root.title("Health Diagnosis Expert System")
root.geometry("550x650")
root.configure(bg="#EAF2F8")
root.resizable(False, False)

title = tk.Label(
    root,
    text="HEALTH EXPERT SYSTEM",
    font=("Arial", 20, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Select the symptoms you are experiencing",
    font=("Arial", 11),
    bg="#EAF2F8"
)
subtitle.pack(pady=5)

fever_var = tk.IntVar()
cough_var = tk.IntVar()
headache_var = tk.IntVar()
sneezing_var = tk.IntVar()
throat_var = tk.IntVar()
pain_var = tk.IntVar()

frame = tk.Frame(root, bg="white", padx=30, pady=20)
frame.pack(pady=15)

symptoms = [
    ("Fever", fever_var),
    ("Cough", cough_var),
    ("Headache", headache_var),
    ("Sneezing", sneezing_var),
    ("Sore Throat", throat_var),
    ("Body Pain", pain_var)
]

for symptom, variable in symptoms:
    tk.Checkbutton(
        frame,
        text=symptom,
        variable=variable,
        font=("Arial", 12),
        bg="white",
        activebackground="white",
        anchor="w",
        width=25
    ).pack(anchor="w", pady=7)

tk.Button(
    root,
    text="DIAGNOSE",
    command=diagnose,
    font=("Arial", 12, "bold"),
    bg="#2471A3",
    fg="white",
    width=18,
    pady=8
).pack(pady=15)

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

output_label = tk.Label(
    root,
    text="Select symptoms and click Diagnose.",
    font=("Arial", 12),
    bg="white",
    fg="#333333",
    width=48,
    height=7,
    wraplength=430,
    justify="center"
)
output_label.pack(pady=20)

tk.Label(
    root,
    text="Educational project only. Not a medical diagnosis.",
    font=("Arial", 9, "italic"),
    bg="#EAF2F8",
    fg="#777777"
).pack(side="bottom", pady=10)

root.mainloop()
