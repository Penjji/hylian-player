import tkinter as tk

from tkinter import ttk


app = tk.Tk()

# Main Window
app.title("Hylian Player")
app.geometry("800x500")
app.columnconfigure(0, weight=1)
app.rowconfigure(0, weight=1)
style = ttk.Style()

style.configure("TFrame", background="#183D2B")

style.configure("TLabel", background="#183D2B", foreground="#E8D9AC")

mainframe = ttk.Frame(app, padding=(3, 3, 12, 12))
mainframe.grid(row=0, column=0, sticky="nsew")
mainframe.rowconfigure(0, weight=1)
mainframe.rowconfigure(1, weight=0)

# Sidebar Frame
sidebar = ttk.Frame(mainframe, padding=3)
sidebar.grid(row=0, column=0, sticky="w")
sidebar_label = ttk.Label(sidebar, text="sidebar starting here!")
sidebar_label.grid(row=0, column=0)

# Music Frame
musicframe = ttk.Frame(mainframe, padding=3)
musicframe.grid(row=0, column=1, sticky="nsew")
musicframe.columnconfigure(1, weight=1)
musicframe_label = ttk.Label(
    musicframe, text="1.awdawdawfawfa\n2.awdawdawdawf\n3.aawfgsegseges"
)
musicframe_label.grid(row=0, column=0)

# Player Bar Frame
playerframe = ttk.Frame(mainframe, padding=3)
playerframe.grid(row=1, column=1, columnspan=2, sticky="ew")
playerframe_label = ttk.Label(playerframe, text="testing playerframe pos")
playerframe_label.grid(row=0, column=0, sticky="ew")

# Keeps it running
app.mainloop()


# # Loop to create 10 columns and make them stretch evenly
# for col in range(10):
#     app.columnconfigure(col, weight=1)

# # Example widgets filling all 10 columns
# for col in range(10):
#     lbl = tk.Label(app, text=f"Col {col}", bg="lightblue", relief="solid")
#     # 'sticky="nsew"' makes the widget fill the entire grid cell
#     lbl.grid(row=0, column=col, padx=5, pady=5, sticky="nsew")
