import tkinter as tk
from tkinter import ttk

app = tk.Tk()

# Window
app.title("Hylian Player")
app.geometry("800x500")
mainframe = ttk.Frame(app, padding=(3, 3, 12, 12))


# Keeps it running
app.mainloop()
