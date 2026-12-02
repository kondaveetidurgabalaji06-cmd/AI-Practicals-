
import tkinter as tk
from tkinter import messagebox

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination


model = DiscreteBayesianNetwork([
    ("Disease", "Fever"),
    ("Disease", "Cough")
])

cpd_disease = TabularCPD(
    variable="Disease",
    variable_card=2,
    values=[
        [0.7],
        [0.3]
    ],
    state_names={
        "Disease": ["No", "Yes"]
    }
)

cpd_fever = TabularCPD(
    variable="Fever",
    variable_card=2,
    values=[
        [0.9, 0.2],
        [0.1, 0.8]
    ],
    evidence=["Disease"],
    evidence_card=[2],
    state_names={
        "Fever": ["No", "Yes"],
        "Disease": ["No", "Yes"]
    }
)

cpd_cough = TabularCPD(
    variable="Cough",
    variable_card=2,
    values=[
        [0.8, 0.3],
        [0.2, 0.7]
    ],
    evidence=["Disease"],
    evidence_card=[2],
    state_names={
        "Cough": ["No", "Yes"],
        "Disease": ["No", "Yes"]
    }
)

model.add_cpds(
    cpd_disease,
    cpd_fever,
    cpd_cough
)


assert model.check_model()

# Create inference engine
inference = VariableElimination(model)



def predict():

    evidence = {}

    if fever_var.get() == 1:
        evidence["Fever"] = "Yes"
    else:
        evidence["Fever"] = "No"

    if cough_var.get() == 1:
        evidence["Cough"] = "Yes"
    else:
        evidence["Cough"] = "No"

    result = inference.query(
        variables=["Disease"],
        evidence=evidence,
        show_progress=False
    )


    no_disease = result.values[0] * 100
    disease = result.values[1] * 100


    output_label.config(
        text=(
            f"DISEASE PROBABILITY: {disease:.2f}%\n\n"
            f"NO DISEASE PROBABILITY: {no_disease:.2f}%"
        ),
        fg="#1565C0"
    )

    if disease >= 50:
        advice_label.config(
            text="Higher estimated probability.\nSeek professional medical advice.",
            fg="red"
        )
    else:
        advice_label.config(
            text="Lower estimated probability.\nMonitor symptoms and seek medical advice if needed.",
            fg="green"
        )



def reset():

    fever_var.set(0)
    cough_var.set(0)

    output_label.config(
        text="Select symptoms and click Predict.",
        fg="black"
    )

    advice_label.config(text="")



root = tk.Tk()

root.title("Bayesian Disease Prediction")
root.geometry("520x500")
root.configure(bg="#EAF2F8")
root.resizable(False, False)


tk.Label(
    root,
    text="BAYESIAN NETWORK",
    font=("Arial", 20, "bold"),
    bg="#EAF2F8",
    fg="#154360"
).pack(pady=20)


tk.Label(
    root,
    text="Disease Prediction System",
    font=("Arial", 13),
    bg="#EAF2F8"
).pack(pady=5)


fever_var = tk.IntVar()
cough_var = tk.IntVar()


frame = tk.Frame(
    root,
    bg="white",
    padx=30,
    pady=20
)

frame.pack(pady=20)


tk.Label(
    frame,
    text="Select Your Symptoms:",
    font=("Arial", 13, "bold"),
    bg="white"
).pack(pady=10)


tk.Checkbutton(
    frame,
    text="Fever",
    variable=fever_var,
    font=("Arial", 12),
    bg="white"
).pack(anchor="w", pady=8)


tk.Checkbutton(
    frame,
    text="Cough",
    variable=cough_var,
    font=("Arial", 12),
    bg="white"
).pack(anchor="w", pady=8)


tk.Button(
    root,
    text="PREDICT",
    command=predict,
    font=("Arial", 12, "bold"),
    bg="#2471A3",
    fg="white",
    width=18,
    pady=8
).pack(pady=8)

tk.Button(
    root,
    text="RESET",
    command=reset,
    font=("Arial", 11, "bold"),
    bg="#85929E",
    fg="white",
    width=18,
    pady=6
).pack()

output_label = tk.Label(
    root,
    text="Select symptoms and click Predict.",
    font=("Arial", 12, "bold"),
    bg="#EAF2F8",
    justify="center"
)

output_label.pack(pady=20)

advice_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    bg="#EAF2F8",
    justify="center"
)

advice_label.pack(pady=5)

tk.Label(
    root,
    text="Educational demonstration only - Not a medical diagnosis.",
    font=("Arial", 9, "italic"),
    bg="#EAF2F8",
    fg="gray"
).pack(side="bottom", pady=10)


root.mainloop()
