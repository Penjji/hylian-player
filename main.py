from core.audio_engine import create_audio_engine
from ui.main_window import create_main_window

# Makes the vlc instance for when the app is opened from main()
def main():
    vlc_instance, player = create_audio_engine()
    create_main_window(vlc_instance, player)


if __name__ == "__main__":
    main()
