import tkinter as tk
from tkinter import ttk

from .music_view import create_music_view
from .player_bar import create_player_bar
from .sidebar import create_sidebar


def create_main_window(vlc_instance,player):
    # Literally makes the application
    app = tk.Tk()

    # Main Window
    app.title("Hylian Player")
    app.geometry("800x500")
    app.columnconfigure(0, weight=1)
    app.rowconfigure(0, weight=1)
    icon = tk.PhotoImage(file="assets/icons/triforce.png")
    app.iconphoto(True, icon)

    style = ttk.Style()  # Color Palette Main Background-#183D28 Dark Panels-#102A1D Borders and accents-#B79A50 Text-#E8D9AC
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
    sidebar.grid(row=0, column=0, sticky="nw")

    # Music Frame
    musicframe = create_music_view(mainframe, vlc_instance, player)
    musicframe.grid(row=0, column=1, sticky="nsew")

    # Player Bar Frame
    playerframe = create_player_bar(mainframe, player)
    playerframe.grid(row=1, column=0, columnspan=2, sticky="ew")

    # Keeps it running
    app.mainloop()
