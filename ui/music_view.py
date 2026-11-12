import tkinter as tk
from tkinter import ttk


def create_music_view(mainframe):
    musicframe = ttk.Frame(mainframe, padding=10)
    musicframe.columnconfigure(1, weight=1)
    musicframe_label = ttk.Label(
        musicframe, text="1.awdawdawfawfa\n2.awdawdawdawf\n3.aawfgsegseges"
    )
    musicframe_label.grid(row=0, column=0)

    return musicframe
