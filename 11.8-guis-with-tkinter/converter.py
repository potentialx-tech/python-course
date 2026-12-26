# Temperature converter with Tkinter
import tkinter as tk
from tkinter import ttk


def convert(event=None):
    try:
        celsius = float(entry.get())
    except ValueError:
        result.config(text="Type a number", foreground="red")
        return
    fahrenheit = celsius * 9 / 5 + 32
    result.config(text=f"{fahrenheit:.1f} °F", foreground="black")


window = tk.Tk()
window.title("Converter")

label = ttk.Label(window, text="Degrees Celsius:")
label.grid(row=0, column=0, padx=10, pady=10)
entry = ttk.Entry(window, width=10)
entry.grid(row=0, column=1, padx=10)
button = ttk.Button(window, text="Convert", command=convert)
button.grid(row=1, column=0, columnspan=2)
result = ttk.Label(window, font=("Helvetica", 16))
result.grid(row=2, column=0, columnspan=2, pady=10)

entry.bind("<Return>", convert)
entry.focus()
window.mainloop()
