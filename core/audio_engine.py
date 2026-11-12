import vlc


def create_audio_engine():
    vlc_instance = vlc.Instance()
    player = vlc_instance.media_player_new()

    media = vlc_instance.media_new("tests/Sarias_song.mp3")
    player.set_media(media)

    return vlc_instance, player


def play_audio(player):
    player.play()


def pause_audio(player):
    player.pause()


def stop_audio(player):
    player.stop()
