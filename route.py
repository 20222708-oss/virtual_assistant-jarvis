import webbrowser
from voice import speak

def extract_route_info(cmd):
    """Tách thông tin từ lệnh giọng nói dạng: 'chỉ đường từ A đến B'"""
    if "từ" in cmd and "đến" in cmd:
        parts = cmd.split("đến")
        start = parts[0].replace("chỉ đường từ", "").strip()
        end = parts[1].strip()
        return start, end
    return None, None

def open_google_maps_route(start, end):
    if start and end:
        start = start.replace(" ", "+")
        end = end.replace(" ", "+")
        url = f"https://www.google.com/maps/dir/{start}/{end}"
        speak(f"Đang chỉ đường từ {start.replace('+', ' ')} đến {end.replace('+', ' ')}.")
        webbrowser.open(url)
    else:
        speak("Không nhận được điểm bắt đầu hoặc điểm đến.")
