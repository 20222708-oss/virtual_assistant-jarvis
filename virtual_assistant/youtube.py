import pywhatkit
from voice import speak

def play_youtube_song(song_name):
    try:
        speak(f"Đang mở {song_name} trên YouTube.")
        pywhatkit.playonyt(song_name)
    except:
        speak("Không mở được YouTube.")