import tkinter as tk
from tkinter import ttk

import calculator

# ============================================================
# WINDOW CONFIGURATION
# ============================================================

root = tk.Tk()
root.title("Python Calculator")
root.geometry("520x740")
root.resizable(False, False)
root.configure(bg="#F3F5F9")


# Color palette
COLORS = {
    "background": "#F3F5F9",
    "card": "#FFFFFF",
    "primary": "#263A59",
    "text": "#273449",
    "secondary": "#7B8798",
    "border": "#E2E8F0",
    "green": "#2E9D61",
    "green_hover": "#24834F",
    "yellow": "#F4C542",
    "yellow_hover": "#E5B52E",
    "result": "#F1F5F9",
    "success_bg": "#E8F5EC",
    "success_text": "#247A45",
    "error_bg": "#FDECEC",
    "error_text": "#C0392B"
}


# ============================================================
# MAIN CONTAINER
# ============================================================

main_frame = tk.Frame(
    root,
    bg=COLORS["background"],
    padx=35,
    pady=25
)

main_frame.pack(fill="both", expand=True)


# ============================================================
# HEADER
# ============================================================

header = tk.Frame(
    main_frame,
    bg=COLORS["background"]
)

header.pack(fill="x", pady=(5, 25))

title = tk.Label(
    header,
    text="Python Calculator",
    font=("Arial", 25, "bold"),
    bg=COLORS["background"],
    fg=COLORS["primary"]
)

title.pack()

subtitle = tk.Label(
    header,
    text="Simple. Fast. Reliable.",
    font=("Arial", 11),
    bg=COLORS["background"],
    fg=COLORS["secondary"]
)

subtitle.pack(pady=(7, 0))


# ============================================================
# CALCULATOR CARD
# ============================================================

card = tk.Frame(
    main_frame,
    bg=COLORS["card"],
    padx=30,
    pady=30,
    highlightthickness=1,
    highlightbackground=COLORS["border"]
)

card.pack(fill="both", expand=True)


# ============================================================
# INPUT FIELDS
# ============================================================

def create_label(parent, text):

    return tk.Label(
        parent,
        text=text,
        font=("Arial", 11, "bold"),
        bg=COLORS["card"],
        fg=COLORS["text"],
        anchor="w"
    )


create_label(card, "First Number").pack(
    fill="x",
    pady=(0, 8)
)

number1 = tk.Entry(
    card,
    font=("Arial", 14),
    bg="#F8FAFC",
    fg=COLORS["text"],
    relief="flat",
    highlightthickness=1,
    highlightbackground=COLORS["border"],
    highlightcolor=COLORS["green"]
)

number1.pack(
    fill="x",
    ipady=12,
    pady=(0, 22)
)

number1.insert(0, "0")


create_label(card, "Second Number").pack(
    fill="x",
    pady=(0, 8)
)

number2 = tk.Entry(
    card,
    font=("Arial", 14),
    bg="#F8FAFC",
    fg=COLORS["text"],
    relief="flat",
    highlightthickness=1,
    highlightbackground=COLORS["border"],
    highlightcolor=COLORS["green"]
)

number2.pack(
    fill="x",
    ipady=12,
    pady=(0, 22)
)

number2.insert(0, "0")


# ============================================================
# OPERATION DROPDOWN
# ============================================================

create_label(card, "Select Operation").pack(
    fill="x",
    pady=(0, 8)
)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Custom.TCombobox",
    padding=11,
    font=("Arial", 12),
    fieldbackground="#F8FAFC",
    background="#F8FAFC",
    foreground=COLORS["text"],
    bordercolor=COLORS["border"]
)

operation = ttk.Combobox(
    card,
    values=[
        "Addition (+)",
        "Subtraction (-)",
        "Multiplication (×)",
        "Division (÷)",
        "Power (^)"
    ],
    state="readonly",
    style="Custom.TCombobox",
    font=("Arial", 12)
)

operation.current(0)

operation.pack(
    fill="x",
    pady=(0, 25)
)


# ============================================================
# RESULT DISPLAY
# ============================================================

result_frame = tk.Frame(
    card,
    bg=COLORS["result"],
    padx=20,
    pady=22
)

result_heading = tk.Label(
    result_frame,
    text="RESULT",
    font=("Arial", 10, "bold"),
    bg=COLORS["result"],
    fg=COLORS["secondary"]
)

result_heading.pack()

result_label = tk.Label(
    result_frame,
    text="---",
    font=("Arial", 25, "bold"),
    bg=COLORS["result"],
    fg=COLORS["text"]
)

result_label.pack(pady=(10, 0))


# ============================================================
# ERROR DISPLAY
# ============================================================

def show_error(message):

    result_frame.config(bg=COLORS["error_bg"])

    result_heading.config(
        bg=COLORS["error_bg"],
        fg=COLORS["error_text"]
    )

    result_label.config(
        bg=COLORS["error_bg"],
        fg=COLORS["error_text"],
        text=message
    )


# ============================================================
# CALCULATE FUNCTION
# ============================================================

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
            background = COLORS["error_bg"]
            heading_color = COLORS["error_text"]
            text_color = COLORS["error_text"]

        else:
            background = COLORS["success_bg"]
            heading_color = COLORS["success_text"]
            text_color = COLORS["success_text"]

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
        show_error("Invalid input")

    except ZeroDivisionError:
        show_error("Undefined")


# ============================================================
# RESET FUNCTION
# ============================================================

def reset():

    number1.delete(0, tk.END)
    number1.insert(0, "0")

    number2.delete(0, tk.END)
    number2.insert(0, "0")

    operation.current(0)

    result_frame.config(bg=COLORS["result"])

    result_heading.config(
        bg=COLORS["result"],
        fg=COLORS["secondary"]
    )

    result_label.config(
        bg=COLORS["result"],
        fg=COLORS["text"],
        text="---"
    )


# ============================================================
# CUSTOM BUTTON CREATION
# ============================================================

def create_custom_button(
    parent,
    text,
    command,
    color,
    hover_color,
    text_color
):

    button = tk.Label(
        parent,
        text=text,
        bg=color,
        fg=text_color,
        font=("Arial", 12, "bold"),
        cursor="hand2",
        padx=15,
        pady=14,
        relief="flat"
    )

    button.bind(
        "<Button-1>",
        lambda event: command()
    )

    button.bind(
        "<Enter>",
        lambda event: button.config(bg=hover_color)
    )

    button.bind(
        "<Leave>",
        lambda event: button.config(bg=color)
    )

    return button


# ============================================================
# BUTTONS
# ============================================================

button_frame = tk.Frame(
    card,
    bg=COLORS["card"]
)

button_frame.pack(
    fill="x",
    pady=(5, 15)
)


# Calculate button
calculate_button = create_custom_button(
    button_frame,
    "Calculate",
    calculate,
    COLORS["green"],
    COLORS["green_hover"],
    "white"
)

calculate_button.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 8)
)


# Reset button
reset_button = create_custom_button(
    button_frame,
    "Reset",
    reset,
    COLORS["yellow"],
    COLORS["yellow_hover"],
    COLORS["primary"]
)

reset_button.pack(
    side="right",
    fill="x",
    expand=True,
    padx=(8, 0)
)


# ============================================================
# DISPLAY RESULT PANEL
# ============================================================

result_frame.pack(
    fill="x",
    pady=(10, 5)
)

# ============================================================
# RUN APPLICATION
# ============================================================

root.mainloop()
