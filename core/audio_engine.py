import vlc

# Starts vlc instance
def create_audio_engine():
    vlc_instance = vlc.Instance()
    player = vlc_instance.media_player_new()

    return vlc_instance, player

# Loads in the what the Listbox collects
def load_audio(vlc_instance, player, audio_path):
    media = vlc_instance.media_new(str(audio_path))
    player.set_media(media)

# Plays current song loading in the 
def play_audio(player):
    player.play()

# Pauses current song
def pause_audio(player):
    player.pause()

# Stops audio file
def stop_audio(player):
    player.stop()
