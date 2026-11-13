import tkinter as tk
from tkinter import ttk

from core.audio_engine import pause_audio, play_audio


def create_player_bar(mainframe, player):

    def update_volume(val):
        # val is passed automatically as a string
        volume_label.config(text=f"Volume: {val}%")
        player.audio_set_volume(int(float(val)))

    def toggle_playback():
        if player.is_playing():
            pause_audio(player)
        else:
            play_audio(player)

    playerframe = ttk.Frame(mainframe, padding=10)

    playerframe_backwards = ttk.Button(playerframe, text="backwards")
    playerframe_backwards.grid(row=0, column=0, padx=(250, 5))

    playerframe_pause = ttk.Button(
        playerframe, text="play/pause", command=toggle_playback
    )
    playerframe_pause.grid(row=0, column=1, padx=5)

    playerframe_forward = ttk.Button(playerframe, text="forward")
    playerframe_forward.grid(row=0, column=2, padx=5)

    volume_slider = ttk.Scale(
        playerframe,
        from_=0,
        to=100,
        orient=tk.HORIZONTAL,
        command=update_volume,
        length=100,
    )

    volume_slider.set(50)  # Set initial volume to 50%
    volume_slider.grid(row=0, column=4, padx=(150, 0), sticky="e")

    volume_label = tk.Label(playerframe, text="Volume: 50%")
    volume_label.grid(row=0, column=5)

    return playerframe
