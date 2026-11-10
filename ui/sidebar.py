import tkinter as tk
from tkinter import ttk


def create_sidebar(mainframe):
    sidebar = ttk.Frame(mainframe, padding=3)

    home_button = ttk.Button(sidebar, text="home", padding=3)
    home_button.grid(row=1, column=0)

    return sidebar
