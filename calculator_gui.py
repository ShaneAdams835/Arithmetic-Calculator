
import tkinter as tk
from tkinter import ttk

import calculator


# Main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("450x480")
root.resizable(False, False)

# Main container
main_frame = tk.Frame(root, padx=25, pady=20)
main_frame.pack(fill="both", expand=True)


# Heading
title = tk.Label(
    main_frame,
    text="Python Calculator",
    font=("Arial", 20, "bold")
)
title.pack(pady=(10, 5))

subtitle = tk.Label(
    main_frame,
    text="Simple. Fast. Reliable.",
    font=("Arial", 10),
    fg="gray"
)
subtitle.pack(pady=(0, 25))


# Input fields
tk.Label(
    main_frame,
    text="Number 1:",
    font=("Arial", 11)
).pack(anchor="w")

number1 = tk.Entry(main_frame, font=("Arial", 12))
number1.pack(fill="x", pady=(5, 15))
number1.insert(0, "0")


tk.Label(
    main_frame,
    text="Number 2:",
    font=("Arial", 11)
).pack(anchor="w")

number2 = tk.Entry(main_frame, font=("Arial", 12))
number2.pack(fill="x", pady=(5, 15))
number2.insert(0, "0")


# Operation dropdown
tk.Label(
    main_frame,
    text="Operation:",
    font=("Arial", 11)
).pack(anchor="w")

operation = ttk.Combobox(
    main_frame,
    values=[
        "Addition (+)",
        "Subtraction (-)",
        "Multiplication (×)",
        "Division (÷)",
        "Power (^)"
    ],
    state="readonly",
    font=("Arial", 11)
)

operation.current(0)
operation.pack(fill="x", pady=(5, 20))


# Result display
result_frame = tk.Frame(
    main_frame,
    bg="#f0f4f8",
    padx=15,
    pady=15
)
result_frame.pack(fill="x", pady=(20, 15))

result_heading = tk.Label(
    result_frame,
    text="RESULT",
    font=("Arial", 10, "bold"),
    bg="#f0f4f8",
    fg="#555555"
)
result_heading.pack()

result_label = tk.Label(
    result_frame,
    text="---",
    font=("Arial", 18, "bold"),
    bg="#f0f4f8",
    fg="#333333"
)
result_label.pack(pady=5)


# Calculate function
def calculate():

    try:
        num1 = float(number1.get())
        num2 = float(number2.get())

        selected_operation = operation.get()

        if selected_operation == "Addition (+)":
            answer = calculator.add(num1, num2)

        elif selected_operation == "Subtraction (-)":
            answer = calculator.subtract(num1, num2)

        elif selected_operation == "Multiplication (×)":
            answer = calculator.product(num1, num2)

        elif selected_operation == "Division (÷)":
            answer = calculator.divide(num1, num2)

        elif selected_operation == "Power (^)":
            answer = calculator.power(num1, num2)

        if answer == "MATH ERROR!":
            background = "#ffebee"
            heading_color = "#c62828"
            text_color = "#b71c1c"
        else:
            background = "#e8f5e9"
            heading_color = "#388e3c"
            text_color = "#1b5e20"

        result_frame.config(bg=background)
        result_heading.config(
            bg=background,
            fg=heading_color
        )
        result_label.config(
            bg=background,
            fg=text_color,
            text=str(answer)
        )

    except ValueError:
        result_frame.config(bg="#ffebee")
        result_heading.config(bg="#ffebee", fg="#c62828")
        result_label.config(
            bg="#ffebee",
            fg="#b71c1c",
            text="Invalid input"
        )


# Reset function
def reset():

    number1.delete(0, tk.END)
    number1.insert(0, "0")

    number2.delete(0, tk.END)
    number2.insert(0, "0")

    operation.current(0)

    result_frame.config(bg="#f0f4f8")
    result_heading.config(bg="#f0f4f8", fg="#555555")
    result_label.config(
        bg="#f0f4f8",
        fg="#333333",
        text="---"
    )


# Buttons
button_frame = tk.Frame(main_frame)
button_frame.pack(fill="x", pady=10)

calculate_button = tk.Button(
    button_frame,
    text="Calculate",
    command=calculate,
    bg="#388e3c",
    fg="white",
    font=("Arial", 11, "bold"),
    relief="flat",
    height=2,
    cursor="hand2"
)
calculate_button.pack(side="left", fill="x", expand=True, padx=(0, 5))

reset_button = tk.Button(
    button_frame,
    text="Reset",
    command=reset,
    bg="#f9a825",
    fg="white",
    font=("Arial", 11, "bold"),
    relief="flat",
    height=2,
    cursor="hand2"
)
reset_button.pack(side="right", fill="x", expand=True, padx=(5, 0))


# Run application
root.mainloop()
