import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def listen(timeout=5):
    r = sr.Recognizer()
    with sr.Microphone() as src:
        r.adjust_for_ambient_noise(src, duration=0.5)
        r.pause_threshold = 1
        print("🎤 Đang lắng nghe...")
        try:
            audio = r.listen(src, timeout=timeout)
            cmd = r.recognize_google(audio, language="vi-VN")
            print("👤 Bạn:", cmd)
            return cmd.lower().strip()
        except sr.WaitTimeoutError:
            speak("Bạn chưa nói gì cả.")
        except sr.UnknownValueError:
            speak("Xin lỗi, tôi không nghe rõ.")
        except sr.RequestError:
            speak("Lỗi kết nối dịch vụ nhận diện.")
    return ""
