import tkinter as tk
from tkinter import ttk, messagebox
from fractions import Fraction

def parse_value(raw):
    raw = raw.strip()
    if "/" in raw:
        parts = raw.split("/")
        if len(parts) != 2:
            raise ValueError("Enter a fraction as numerator/denominator.")
        denominator = Fraction(parts[1].strip())
        if denominator == 0:
            raise ZeroDivisionError("Denominator cannot be zero.")
        return Fraction(parts[0].strip()) / denominator
    return Fraction(raw)

def calculate():
    try:
        value = parse_value(number_entry.get())
        limit = int(limit_entry.get())
        if limit < 1:
            raise ValueError("Maximum denominator must be at least 1.")

        if unit_var.get():
            result = min((Fraction(1, q) for q in range(1, limit + 1)),
                         key=lambda f: abs(f - value))
            heading = f"Closest fraction with numerator 1 (denominator <= {limit})"
        else:
            result = value.limit_denominator(limit)
            heading = f"Closest fraction (denominator <= {limit})"

        error = "undefined (original value is zero)" if value == 0 else (
            f"{float(abs((result-value)/value)*100):.8g}%")
        output.config(state="normal")
        output.delete("1.0", tk.END)
        output.insert(tk.END,
            f"{heading}\n\n"
            f"Original:              {value} = {float(value):.12g}\n"
            f"Approximation:         {result}\n"
            f"Approximated decimal:  {float(result):.12g}\n"
            f"Absolute error:        {float(abs(result-value)):.8g}\n"
            f"Percentage error:      {error}")
        output.config(state="disabled")
    except (ValueError, ZeroDivisionError, OverflowError) as e:
        messagebox.showerror("Input error", str(e))

root = tk.Tk()
root.title("Fraction Simplifier")
root.geometry("620x390")
root.minsize(540, 340)
frame = ttk.Frame(root, padding=18)
frame.pack(fill="both", expand=True)

ttk.Label(frame, text="Fraction Simplifier",
          font=("Segoe UI", 17, "bold")).pack(anchor="w")
ttk.Label(frame, text="Enter a decimal or fraction, e.g. 15368.53/48693").pack(
    anchor="w", pady=(5, 12))

row = ttk.Frame(frame)
row.pack(fill="x")
ttk.Label(row, text="Number or fraction:").grid(row=0, column=0, sticky="w", pady=5)
number_entry = ttk.Entry(row, width=35)
number_entry.grid(row=0, column=1, sticky="ew", padx=10, pady=5)
number_entry.insert(0, "15368.53/48693")
ttk.Label(row, text="Maximum denominator:").grid(row=1, column=0, sticky="w", pady=5)
limit_entry = ttk.Entry(row, width=10)
limit_entry.grid(row=1, column=1, sticky="w", padx=10, pady=5)
limit_entry.insert(0, "99")

unit_var = tk.BooleanVar(value=False)
ttk.Checkbutton(frame, text="Require numerator to be 1",
                variable=unit_var).pack(anchor="w", pady=8)
ttk.Button(frame, text="Convert", command=calculate).pack(anchor="w")
output = tk.Text(frame, height=9, wrap="word", font=("Consolas", 10),
                 padx=8, pady=8)
output.pack(fill="both", expand=True, pady=(12, 0))
output.insert("1.0", "Your result will appear here.")
output.config(state="disabled")
number_entry.bind("<Return>", lambda event: calculate())
root.mainloop()
