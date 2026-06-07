from voice import speak, listen
from weather import get_weather
from utils import get_current_time
from virtual_assistant.youtube import play_youtube_song  # <- truy cập file youtube
from virtual_assistant.wiki import search_wikipedia_and_open  # <- truy cập file wiki
from route import extract_route_info, open_google_maps_route
import webbrowser

def main():
    speak("Xin chào, tôi là JARVIS.")
    while True:
        cmd = listen()
        if not cmd:
            continue

        if "thời tiết" in cmd:
            get_weather()
        elif "mấy giờ" in cmd:
            speak(get_current_time())
        elif "mở trình duyệt" in cmd:
            webbrowser.open("https://www.google.com")
            speak("Đã mở trình duyệt.")
        elif "mở bài nhạc" in cmd or "mở youtube" in cmd:
            song = cmd.replace("mở bài nhạc", "").replace("mở youtube", "").strip()
            if not song:
                speak("Bạn muốn nghe bài gì?")
                song = listen()
            play_youtube_song(song)
        elif "tìm kiếm thông tin" in cmd:
            topic = cmd.replace("tìm kiếm thông tin", "").strip()
            if not topic:
                speak("Bạn muốn tìm kiếm về điều gì?")
                topic = listen()
            search_wikipedia_and_open(topic)
        elif "chỉ đường từ" in cmd and "đến" in cmd:
            start, end = extract_route_info(cmd)
            open_google_maps_route(start, end)
        elif "đóng chương trình" in cmd:
            speak("Tạm biệt!")
            break
        else:
            speak("Tôi chưa hiểu lệnh này.")

if __name__ == "__main__":
    main()

