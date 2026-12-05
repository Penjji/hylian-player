import vlc


def create_audio_engine():
    vlc_instance = vlc.Instance()
    player = vlc_instance.media_player_new()

    media = vlc_instance.media_new("tests/Sarias_song.mp3")
    player.set_media(media)

    return vlc_instance, player


def play_audio(player):
    player.play() # Play the audio using the VLC player


def pause_audio(player):
    player.pause() # Pause the audio playback


def stop_audio(player):
    player.stop() # Stop the audio playback (not sure what this is needed for)

def next_song(player):
    player.skip()  # Skip to the next song in the playlist

def previous_song(player):
    player.previous()  # Go back to the previous song in the playlist
    