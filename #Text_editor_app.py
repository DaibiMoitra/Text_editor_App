#Text_editor_app.py
import tkinter as tk
from tkinter import filedialog, messagebox

# ----------------- Functions -----------------

def new_file():
    text.delete(1.0, tk.END)

def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    if file_path:
        with open(file_path, "r", encoding="utf-8") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())

def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(text.get(1.0, tk.END))
        messagebox.showinfo("Info", "File Saved Successfully")

# ----------------- Main Window -----------------

root = tk.Tk()  # ✅ Must be Tk with capital T
root.title("Simple Text Editor")
root.geometry("800x600")

# ----------------- Menu -----------------

menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# ----------------- Text Area -----------------

text = tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica", 12),
    fg="blue"
)
text.pack(expand=True, fill="both")

# ----------------- Run -----------------

root.mainloop()