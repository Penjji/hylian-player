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

    # Start of the Nested Frames
    playerbar = ttk.Frame(mainframe, padding=10)
    playerbar.columnconfigure(0, weight=1)
    playerbar.columnconfigure(1, weight=2)
    playerbar.columnconfigure(2, weight=1)

    # Frame for playback buttons
    playback = ttk.Frame(playerbar, padding=10)
    playback.grid(row=0, column=1, sticky="s")

    playback_backwards = ttk.Button(playback, text="backwards")
    playback_backwards.grid(row=0, column=0, padx=5)

    playback_pause = ttk.Button(playback, text="play/pause", command=toggle_playback)
    playback_pause.grid(row=0, column=1, padx=5)

    playback_forward = ttk.Button(playback, text="forward")
    playback_forward.grid(row=0, column=2, padx=5)

    # Frame for Volume
    volume_slider_frame = ttk.Frame(playerbar, padding=10)
    volume_slider_frame.grid(row=0, column=2, sticky="e")

    volume_slider = ttk.Scale(
        volume_slider_frame,
        from_=0,
        to=100,
        orient=tk.HORIZONTAL,
        command=update_volume,
        length=100,
    )
    volume_slider.set(50)  # Set initial volume to 50%
    volume_slider.grid(row=0, column=0, padx=0, sticky="e")

    volume_label = tk.Label(volume_slider_frame, text="Volume: 50%")
    volume_label.grid(row=0, column=1)

    # Frame for Now Playing
    now_playing_frame = ttk.Frame(playerbar, padding=10)
    now_playing_frame.grid(row=0, column=0, sticky="w", padx=5)

    now_playing_label = ttk.Label(
        now_playing_frame, text="Now Playing\nBLALHBLAH\nBLAHBLAHMAKERBLAH"
    )
    now_playing_label.grid(row=0, column=0)

    return playerbar
