import tkinter as tk
from tkinter import ttk

from .music_view import create_music_view
from .player_bar import create_player_bar
from .sidebar import create_sidebar


def create_main_window():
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
    mainframe.columnconfigure(0, weight=0)
    mainframe.columnconfigure(1, weight=1)

    # Sidebar Frame
    sidebar = create_sidebar(mainframe)
    sidebar.grid(row=0, column=0, sticky="ns")

    # Music Frame
    musicframe = create_music_view(mainframe)
    musicframe.grid(row=0, column=1, sticky="nsew")

    # Player Bar Frame
    playerframe = create_player_bar(mainframe)
    playerframe.grid(row=1, column=0, columnspan=2, sticky="ew")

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
