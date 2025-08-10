import speakModule as speak
import Greeting as great



if __name__ == "__main__":
    while True:
        command = speak.takeCommand().lower()
        if command in ["hello", "hey mj", "mj", "hello mj"]:
            great.greetMe()
        while True:
            
        
           