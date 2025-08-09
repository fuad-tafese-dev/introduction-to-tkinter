import tkinter as tk

window = tk.Tk()
window.title("Mile to Km Converter")
window.minsize(width=400, height=200)
window.config(padx=200, pady=100)

def calculate():

    total = round(float(entry.get()) * 1.6, 2)
    result.config(text=total)
# Creating widgets
label1 = tk.Label(window, text="is equal to", bg="lightblue")
label2 = tk.Label(window, text="Miles", bg="lightgreen")
label3 = tk.Label(window, text="Km", bg="lightcoral")
result = tk.Label(window, text='0', bg="lightcoral",)
entry = tk.Entry(width=10)
entry.insert(index=0, string="0")
button1 = tk.Button(window, text="calculate", command=calculate)



# Using grid method
label1.grid(row=1, column=0, padx=10, pady=10)   # First row, first column
result.grid(row=1, column=1, padx=10, pady=10)
label2.grid(row=0, column=2, padx=10, pady=10)   # First row, second column
label3.grid(row=1, column=2, padx=10, pady=10)       # Second row, spans two columns
button1.grid(row=2, column=1, padx=10, pady=10)        # Sticks to the east (right side)
entry.grid(row=0, column=1, padx=10, pady=10)
# button2.grid(row=2, column=1, sticky="w")        # Sticks to the west (left side)

window.mainloop()
