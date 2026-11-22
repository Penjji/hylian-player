from tkinter import font, ttk
from tkinter import *


def create_music_view(mainframe):
    musicframe = ttk.Frame(mainframe, padding=10)
    musicframe.columnconfigure(1, weight=1)
    custom_font = font.Font(family="Hylia Serif Beta", size=24)

    musicframe_label = ttk.Label(
        musicframe,
        text="1.ogseijgsoiejg\n2.awdawdawdawf\n3.aawfgsegseges",
        font=custom_font,
    )
    musicframe_label.grid(row=0, column=0)

    musicframe_button = ttk.Button(musicframe, text="Import Music")
    musicframe_button.grid(row=0, column=1, sticky="e")

    return musicframe
