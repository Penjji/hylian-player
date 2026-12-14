import vlc


def create_audio_engine():
    vlc_instance = vlc.Instance()
    player = vlc_instance.media_player_new()

    return vlc_instance, player


def load_audio(vlc_instance, player, audio_path):
    media = vlc_instance.media_new(str(audio_path))
    player.set_media(media)


def play_audio(player):
    player.play()


def pause_audio(player):
    player.pause()


def stop_audio(player):
    player.stop()
