from tkinter import filedialog


def file_picker():
    filenames = filedialog.askopenfilenames(
        filetypes=[
            ("MP3 files", "*.mp3"),
            ("WAV files", "*.wav"),
            ("FLAC files", "*.flac"),
            ("M4A files", "*.m4a"),
        ]
    )
    return filenames


print(file_picker())
