from tkinter import filedialog, font, ttk
from pathlib import Path
from tkinter import Listbox


def create_music_view(mainframe):

    def import_music():
        mp3_files = file_picker()
        if not mp3_files:
            return

        musicframe_list_box.delete(0, "end")
        for audio_file in mp3_files:
            musicframe_list_box.insert("end", audio_file.stem)  # name without ".mp3"
            print(audio_file)

    musicframe = ttk.Frame(mainframe, padding=10)
    musicframe.columnconfigure(1, weight=1)
    custom_font = font.Font(family="Hylia Serif Beta", size=24)

    musicframe_list_box = Listbox(
        musicframe,
        font=custom_font,
        background="#183D2B",
        foreground="#E8D9AC",
    )
    musicframe_list_box.grid(row=0, column=0)

    musicframe_button = ttk.Button(musicframe, text="Import Music", command=import_music)
    musicframe_button.grid(row=0, column=1, sticky="e")

    return musicframe


def file_picker():
    folder = filedialog.askdirectory()
    if not folder:  # user hit Cancel
        return []

    folder_path = Path(folder)
    extensions = {".mp3", ".wav", ".flac", ".m4a"}

    audio_files = [
    path for path in folder_path.iterdir()
    if path.is_file() and path.suffix.lower() in extensions
]

    return sorted(audio_files)


