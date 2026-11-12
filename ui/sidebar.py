# import tkinter as tk
from tkinter import ttk


def create_sidebar(mainframe):
    sidebar = ttk.Frame(mainframe, padding=5)

    home_button = ttk.Button(sidebar, text="Home")
    home_button.pack(fill="x", pady=5)

    library_button = ttk.Button(sidebar, text="Library")
    library_button.pack(fill="x", pady=5)

    playlist_button = ttk.Button(sidebar, text="Playlists")
    playlist_button.pack(fill="x", pady=5)

    return sidebar
