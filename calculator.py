import tkinter as tk
import math

# Function to evaluate expression
def evaluate(event=None):
    try:
        expression = entry.get()
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(eval(expression)))
    except Exception as e:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Function to handle button click
def button_click(value):
    entry.insert(tk.END, value)

# Function to clear the entry
def clear():
    entry.delete(0, tk.END)

# Create main window
root = tk.Tk()
root.title("Scientific Calculator")

# Entry widget
entry = tk.Entry(root, width=30, font=('Arial', 16), bd=5)
entry.grid(row=0, column=0, columnspan=5)
entry.bind("<Return>", evaluate)

# Button layout
buttons = [
    ['7', '8', '9', '/', 'sin'],
    ['4', '5', '6', '-', 'cos'],
    ['1', '2', '3', '*', 'tan'],
    ['0', '.', '+', '(', ')'],
    ['C', 'sqrt', '^', 'log', '=']
]

# Create buttons
for r, row in enumerate(buttons):
    for c, button_text in enumerate(row):
        if button_text == '=':
            btn = tk.Button(root, text=button_text, width=5, height=2, command=evaluate)
        elif button_text == 'C':
            btn = tk.Button(root, text=button_text, width=5, height=2, command=clear)
        else:
            btn = tk.Button(root, text=button_text, width=5, height=2,
                            command=lambda value=button_text: button_click(value))
        btn.grid(row=r + 1, column=c)

# Additional functions for scientific operations
def scientific_function(func):
    try:
        value = entry.get()
        entry.delete(0, tk.END)
        if func == "sqrt":
            result = math.sqrt(float(value))
        elif func == "log":
            result = math.log10(float(value))
        elif func == "sin":
            result = math.sin(math.radians(float(value)))
        elif func == "cos":
            result = math.cos(math.radians(float(value)))
        elif func == "tan":
            result = math.tan(math.radians(float(value)))
        entry.insert(tk.END, str(result))
    except Exception as e:
        entry.insert(tk.END, "Error")

# Bind functions to buttons
special_buttons = {
    'sqrt': lambda: scientific_function("sqrt"),
    'log': lambda: scientific_function("log"),
    'sin': lambda: scientific_function("sin"),
    'cos': lambda: scientific_function("cos"),
    'tan': lambda: scientific_function("tan"),
    '^': lambda: button_click("**")
}

# Assign commands to special buttons
for btn_text, cmd in special_buttons.items():
    for r, row in enumerate(buttons):
        if btn_text in row:
            btn = tk.Button(root, text=btn_text, width=5, height=2, command=cmd)
            btn.grid(row=r + 1, column=row.index(btn_text))

root.mainloop()
