from tkinter import ttk


def create_sidebar(mainframe):
    sidebar = ttk.Frame(mainframe, padding=5)
    # TODO
    home_button = ttk.Button(sidebar, text="Home")
    home_button.pack(fill="x", pady=(25, 0))
    # TODO
    library_button = ttk.Button(sidebar, text="Scrape playlists")
    library_button.pack(fill="x", pady=(125, 0))
    # TODO
    playlist_button = ttk.Button(sidebar, text="Playlists")
    playlist_button.pack(fill="x", pady=20)

    return sidebar
