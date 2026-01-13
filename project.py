import tkinter as tk

#initialization
root = tk.Tk()
root.geometry("1000x300")
root.title("Table Creator")

#actions and functions
def printi():
    nami = entry.get()
    degree = int(entry.get())

#buttons

entry= tk.Entry(root)
entry.pack()
tk.Button(root, text="create",command=lambda:printi()).pack()

root.mainloop()