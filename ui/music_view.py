from tkinter import filedialog, font, ttk
from pathlib import Path
from tkinter import Listbox
from core.audio_engine import load_audio, play_audio

def create_music_view(mainframe, vlc_instance, player):
    # The index for the songs TODO skip and rewind button with this I think
    audio_files = []
    def select_song(event):
        selection = musicframe_list_box.curselection()
        print("Selection:", selection)
        
        if not selection:
            return

        selected_index = selection[0]
        selected_audio = audio_files[selected_index]
        print("Selected file:", selected_audio)
        print("File exists:", selected_audio.exists())

        load_audio(vlc_instance, player, selected_audio)
        print("Loading audio...")

        result = player.play()
        print("VLC play result:", result)

        musicframe.after(
        1500,
        lambda: print("VLC state:", player.get_state())
        )

    def import_music():
        nonlocal audio_files

        audio_files = file_picker()
        if not audio_files:
            return
        #Takes off the path and extensions
        musicframe_list_box.delete(0, "end")

        for audio_file in audio_files:
            musicframe_list_box.insert("end", audio_file.stem)

    musicframe = ttk.Frame(mainframe, padding=10)
    musicframe.columnconfigure(1, weight=1)
    custom_font = font.Font(family="Hylia Serif Beta", size=24)

    musicframe_list_box = Listbox(
        musicframe,
        font=custom_font,
        background="#183D2B",
        foreground="#E8D9AC",
    )
    musicframe_list_box.bind("<<ListboxSelect>>", select_song)
    musicframe_list_box.grid(row=0, column=0)

    musicframe_button = ttk.Button(musicframe, text="Import Music", command=import_music)
    musicframe_button.grid(row=0, column=1, sticky="e")

    return musicframe


def file_picker():
    folder = filedialog.askdirectory()
    if not folder:  # User hit Cancel
        return []
    # Lets all these file extensions through
    folder_path = Path(folder)
    extensions = {".mp3", ".wav", ".flac", ".m4a"}
    #  ?
    audio_files = [
    path for path in folder_path.iterdir()
    if path.is_file() and path.suffix.lower() in extensions
]

    return sorted(audio_files)


