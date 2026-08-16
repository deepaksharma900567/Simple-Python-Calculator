import tkinter as tk
from tkinter import messagebox
import re

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("360x520")
        self.root.resizable(False, False)

        self.expression = ""
        self.display_var = tk.StringVar(value="0")

        # Colors
        bg = "#111827"
        display_bg = "#1F2937"
        number_bg = "#374151"
        operator_bg = "#2563EB"
        action_bg = "#DC2626"
        equal_bg = "#059669"
        text = "#F9FAFB"

        self.root.configure(bg=bg)

        title = tk.Label(
            root, text="PYTHON CALCULATOR",
            font=("Arial", 16, "bold"),
            bg=bg, fg=text
        )
        title.pack(pady=(18, 10))

        display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Arial", 28, "bold"),
            justify="right",
            bg=display_bg,
            fg=text,
            insertbackground=text,
            relief="flat",
            bd=0
        )
        display.pack(fill="x", padx=18, ipady=18)
        display.configure(state="readonly")

        buttons_frame = tk.Frame(root, bg=bg)
        buttons_frame.pack(fill="both", expand=True, padx=18, pady=18)

        buttons = [
            ("C", 0, 0, action_bg), ("⌫", 0, 1, action_bg),
            ("%", 0, 2, operator_bg), ("÷", 0, 3, operator_bg),
            ("7", 1, 0, number_bg), ("8", 1, 1, number_bg),
            ("9", 1, 2, number_bg), ("×", 1, 3, operator_bg),
            ("4", 2, 0, number_bg), ("5", 2, 1, number_bg),
            ("6", 2, 2, number_bg), ("−", 2, 3, operator_bg),
            ("1", 3, 0, number_bg), ("2", 3, 1, number_bg),
            ("3", 3, 2, number_bg), ("+", 3, 3, operator_bg),
            ("0", 4, 0, number_bg), (".", 4, 1, number_bg),
            ("=", 4, 2, equal_bg)
        ]

        for label, row, col, color in buttons:
            colspan = 2 if label == "=" else 1
            btn = tk.Button(
                buttons_frame,
                text=label,
                font=("Arial", 16, "bold"),
                bg=color,
                fg=text,
                activebackground=color,
                activeforeground=text,
                relief="flat",
                bd=0,
                command=lambda value=label: self.handle_input(value)
            )
            btn.grid(row=row, column=col, columnspan=colspan,
                     sticky="nsew", padx=4, pady=4)

        for i in range(5):
            buttons_frame.rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.columnconfigure(i, weight=1)

        footer = tk.Label(
            root, text="Built with Python • Tkinter",
            font=("Arial", 9),
            bg=bg, fg="#9CA3AF"
        )
        footer.pack(pady=(0, 12))

        self.root.bind("<Key>", self.keyboard_input)
        self.root.focus_set()

    def update_display(self):
        self.display_var.set(self.expression if self.expression else "0")

    def handle_input(self, value):
        if value == "C":
            self.expression = ""
        elif value == "⌫":
            self.expression = self.expression[:-1]
        elif value == "=":
            self.calculate()
            return
        else:
            mapping = {"×": "*", "÷": "/", "−": "-"}
            value = mapping.get(value, value)
            self.expression += value

        self.update_display()

    def keyboard_input(self, event):
        key = event.char
        if key in "0123456789.+-*/%":
            self.expression += key
            self.update_display()
        elif event.keysym == "Return":
            self.calculate()
        elif event.keysym == "BackSpace":
            self.expression = self.expression[:-1]
            self.update_display()
        elif event.keysym == "Escape":
            self.expression = ""
            self.update_display()

    def calculate(self):
        if not self.expression:
            return

        # Allow only calculator characters.
        if not re.fullmatch(r"[0-9+\-*/%.() ]+", self.expression):
            messagebox.showerror("Invalid Input", "Please enter a valid calculation.")
            return

        try:
            result = eval(self.expression, {"__builtins__": {}}, {})
            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.expression = str(result)
            self.update_display()
        except ZeroDivisionError:
            messagebox.showerror("Math Error", "Cannot divide by zero.")
        except Exception:
            messagebox.showerror("Invalid Calculation", "Please check your expression.")

if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()
