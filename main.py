import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.title("Pooja's Editor")
root.geometry("800x600")

# ---------------------- TEXT AREA ----------------------
scrollbar = tk.Scrollbar(root)

text = tk.Text(
    root,
    wrap=tk.WORD,
    font=("Arial", 14),
    undo=True,
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=text.yview)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
text.pack(expand=True, fill=tk.BOTH)

# ---------------------- FUNCTIONS ----------------------

def update_status(event=None):
    chars = len(text.get("1.0", "end-1c"))
    status.config(text=f"Characters : {chars}")


def new_file():
    answer = messagebox.askyesno(
        "New File",
        "Do you want to clear the current text?"
    )

    if answer:
        text.delete("1.0", tk.END)
        update_status()


def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if file_path:
        with open(file_path, "r") as file:
            content = file.read()

        text.delete("1.0", tk.END)
        text.insert(tk.END, content)
        update_status()


def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get("1.0", tk.END))

        messagebox.showinfo("Saved", "File saved successfully!")


def save_as():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get("1.0", tk.END))

        messagebox.showinfo("Saved", "File saved successfully!")


def cut():
    text.event_generate("<<Cut>>")


def copy():
    text.event_generate("<<Copy>>")


def paste():
    text.event_generate("<<Paste>>")


def undo():
    try:
        text.edit_undo()
    except:
        pass


def redo():
    try:
        text.edit_redo()
    except:
        pass


def select_all():
    text.tag_add(tk.SEL, "1.0", tk.END)
    text.mark_set(tk.INSERT, "1.0")
    text.see(tk.INSERT)


def about():
    messagebox.showinfo(
        "About",
        "Pooja's Editor\n\nVersion 1.0\nBuilt using Python Tkinter."
    )


# ---------------------- MENU BAR ----------------------

menu = tk.Menu(root)
root.config(menu=menu)

# File Menu
file_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New (Ctrl+N)", command=new_file)
file_menu.add_command(label="Open (Ctrl+O)", command=open_file)
file_menu.add_command(label="Save (Ctrl+S)", command=save_file)
file_menu.add_command(label="Save As", command=save_as)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# Edit Menu
edit_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Edit", menu=edit_menu)

edit_menu.add_command(label="Undo (Ctrl+Z)", command=undo)
edit_menu.add_command(label="Redo (Ctrl+Y)", command=redo)
edit_menu.add_separator()
edit_menu.add_command(label="Cut (Ctrl+X)", command=cut)
edit_menu.add_command(label="Copy (Ctrl+C)", command=copy)
edit_menu.add_command(label="Paste (Ctrl+V)", command=paste)
edit_menu.add_separator()
edit_menu.add_command(label="Select All (Ctrl+A)", command=select_all)

# Help Menu
help_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Help", menu=help_menu)

help_menu.add_command(label="About", command=about)

# ---------------------- STATUS BAR ----------------------

status = tk.Label(
    root,
    text="Characters : 0",
    bd=1,
    relief=tk.SUNKEN,
    anchor="e"
)

status.pack(side=tk.BOTTOM, fill=tk.X)

text.bind("<KeyRelease>", update_status)

# ---------------------- SHORTCUT KEYS ----------------------

root.bind("<Control-n>", lambda e: new_file())
root.bind("<Control-o>", lambda e: open_file())
root.bind("<Control-s>", lambda e: save_file())

root.bind("<Control-z>", lambda e: undo())
root.bind("<Control-y>", lambda e: redo())

root.bind("<Control-x>", lambda e: cut())
root.bind("<Control-c>", lambda e: copy())
root.bind("<Control-v>", lambda e: paste())

root.bind("<Control-a>", lambda e: select_all())

# ---------------------- START ----------------------

update_status()

root.mainloop()