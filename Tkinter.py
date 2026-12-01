import tkinter as tk

def convert():
    try:
        celsius = float(temp_entry.get())
    except ValueError:
        result_label.config(text = "Please enter a numeric value")
        return
    fahrenheit = (celsius * 1.8) + 32
    result_label.configure(text=str(f"fahrenheit: {fahrenheit}"))

def clear():
    temp_entry.delete(0, tk.END)
    result_label.config(text="")

window = tk.Tk()
window.title("Temp converter")
window.geometry("500x100")

tk.Button(window,text = "Clear", command = clear).grid(row=1, column=2, padx=10, pady=10)
temp_entry = tk.Entry(window)
tk.Label(window, text="Celsius").grid(row=0, column=0, padx=10, pady=10) #ten pixel padding
temp_entry = tk.Entry(window)
temp_entry.grid(row=0, column=1, padx=10, pady=10)
tk.Button(window,text = "Convert", command = convert).grid(row=1, column=0, padx=10, pady=10)

result_label = tk.Label(window, text = "")
result_label.grid(row=1, column=1, padx=10, pady=10)

window.mainloop()