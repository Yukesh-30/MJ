import datetime
import speakModule as s
def greetMe():
    hour = datetime.datetime.now().hour
    if hour < 12:
        s.speak("Good morning Yuki!,How can I assist you today?")
    elif 12 <= hour < 18:
        s.speak("Good afternoon Yuki!,How can I assist you today?")
    else:
        s.speak("Good evening Yuki!,How can I assist you today?")