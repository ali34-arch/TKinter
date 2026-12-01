import tkinter as tk
from tkinter import messagebox

# Functions for menu commands
def new_file():
    messagebox.showinfo("New File", "Creating a new file...")

def open_file():
    messagebox.showinfo("Open File", "Opening a file...")

def save_file():
    messagebox.showinfo("Save File", "Saving the file...")

def about_app():
    messagebox.showinfo("About", "Tkinter Main Menu Example\nVersion 1.0")

# Create main window
root = tk.Tk()
root.title("Tkinter Main Menu Example")
root.geometry("400x300")

# Create the menu bar
menubar = tk.Menu(root)

# File Menu
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menubar.add_cascade(label="File", menu=file_menu)

# Edit Menu
edit_menu = tk.Menu(menubar, tearoff=0)
edit_menu.add_command(label="Cut")
edit_menu.add_command(label="Copy")
edit_menu.add_command(label="Paste")
menubar.add_cascade(label="Edit", menu=edit_menu)

# Help Menu
help_menu = tk.Menu(menubar, tearoff=0)
help_menu.add_command(label="About", command=about_app)
menubar.add_cascade(label="Help", menu=help_menu)

# Configure the menu bar
root.config(menu=menubar)

# Run the application
root.mainloop()