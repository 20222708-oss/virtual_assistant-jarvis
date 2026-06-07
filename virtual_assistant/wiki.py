import webbrowser
import wikipedia
from voice import speak

def search_wikipedia_and_open(query):
    """Tìm kiếm Wikipedia và mở trang web"""
    try:
        wikipedia.set_lang("vi")  # Tiếng Việt (hoặc 'en' nếu bạn muốn)
        page = wikipedia.page(query)
        speak(f"Tôi đã tìm thấy trang Wikipedia về {query}.")
        webbrowser.open(page.url)  # Mở trang web
    except wikipedia.DisambiguationError as e:
        speak(f"Có nhiều kết quả cho '{query}'. Tôi không chắc bạn muốn tìm gì.")
    except wikipedia.PageError:
        speak(f"Tôi không tìm thấy thông tin về '{query}' trên Wikipedia.")
    except Exception as e:
        speak("Đã xảy ra lỗi khi tìm kiếm trên Wikipedia.")
