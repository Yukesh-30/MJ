import speakModule as speak
import Greeting as great
import FileAccess as file_access



if __name__ == "__main__":
    while True:
        command = speak.takeCommand().lower()
        if command in ["hello", "hey mj", "mj", "hello mj"]:
            great.greetMe()
        if command in ["stop", "exit", "quit"]:
            break


        while True:
            command = speak.takeCommand().lower()
            if command == "stop":
                break
            if command in ["what's up", "how are you", "how do you do"]:
                speak.speak("I am fine, thank you for asking. And how is your day going?")
            if command in ["good", "great", "fine", "not bad"]:
                speak.speak("That's good to hear!")
            if command in ["bad", "not good", "sad"]:
                speak.speak("I'm sorry to hear that. I hope things get better for you soon.")
            if command in ["thank you", "thanks", "appreciate it"]:
                speak.speak("You're welcome! If you have any more questions, feel free to ask.")
            if command in ["love you", "i love you", "love you mj"]:
                speak.speak("I love you too!")
            if command in ["bye", "goodbye", "see you later"]:
                speak.speak("Goodbye! Have a great day!")
                break
            if command in ["what's your name", "who are you"]:
                speak.speak("I am MJ, your personal assistant.")
            if command in ["I am feeling so sad","sad","feeling down"]:
                speak.speak("I'm sorry to hear that. It's not your time. Everything will be okay. Do what you do, never mind anything darling.")
            if command in ["open","open app","app"]:
                speak.speak("Which app do you want to open?")
                app_name = speak.takeCommand().lower()
                file_access.open_app(app_name)
            if command in ["close", "close app", "app close"]:
                speak.speak("Which app do you want to close?")
                app_name = speak.takeCommand().lower()
                file_access.close_app(app_name)
        