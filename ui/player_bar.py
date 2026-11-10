import tkinter as tk
from tkinter import ttk


def create_player_bar(mainframe):
    playerframe = ttk.Frame(mainframe, padding=3)

    playerframe_backwards = ttk.Button(text="backwards")
    playerframe_backwards.grid(row=1, column=0)

    playerframe_pause = ttk.Button(text="play/pause")
    playerframe_pause.grid(row=2, column=0)

    playerframe_forward = ttk.Button(text="forward")
    playerframe_forward.grid(row=3, column=0)

    return playerframe
