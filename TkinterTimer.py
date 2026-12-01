import tkinter as tk
import time

def timer_system(total_seconds):
    if total_seconds >= 0:
        result_label.config(text = {total_seconds})
        time.sleep(1)
        widget.after(100, timer_system, total_seconds -1)
    else:
        result_label.config(text = "Timer completed!")


def Begin():
    try:
        hour = int(hour_entry.get())
        minute = int(minute_entry.get())
        second = int(seconds_entry.get())

    except ValueError:
        result_label.config(text = "Please enter a numeric value")
        return

    total_seconds = (hour * 3600) + (minute * 60) + second
    timer_system(total_seconds)

widget = tk.Tk()
widget.title("Timer")
widget.configure(background="black")
widget.geometry("250x200")

#tk.Button(widget,command = timer_system).grid(row=4, column=1, padx=10, pady=10)
tk.Label(widget, text="Hours:", bg = "black", fg = "white").grid(row=0, column=1)
hour_entry = tk.Entry(widget)
hour_entry.config(bg="pink")
hour_entry.grid(row=0, column=2, padx=10, pady=10)

tk.Label(widget, text="Minutes:", bg = "black",fg = "white").grid(row=1, column=1)
minute_entry = tk.Entry(widget)
minute_entry.config(bg="pink")
minute_entry.grid(row=1, column=2, padx=10, pady=10)

tk.Label(widget, text="Seconds:", bg = "black", fg = "white").grid(row=2, column=1)
seconds_entry = tk.Entry(widget)
seconds_entry.config(bg="pink")
seconds_entry.grid(row=2, column=2, padx=10, pady=10)

tk.Button(widget,text = "Start timer", command = Begin, bg = "pink").grid(row=4, column=1, padx=10, pady=10)

result_label = tk.Label(widget, text = "", bg = "black", fg = "white")
result_label.grid(row=4, column=2, padx=10, pady=10)

widget.mainloop()