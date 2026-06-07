import unicodedata
import datetime

def normalize(text):
    nf = unicodedata.normalize('NFD', text)
    return "".join(c for c in nf if unicodedata.category(c) != 'Mn').lower()

def get_current_time():
    now = datetime.datetime.now()
    return f"Bây giờ là {now.hour} giờ {now.minute} phút."
