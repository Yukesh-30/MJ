import os
import pyttsx3
import speech_recognition as sr # Importing the necessary libraries
import speakModule as speakModule
APP_COMMANDS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",  # Use calc.exe for broader compatibility, or Calculator.exe for Win10/11
    "command prompt": "start cmd",
    "cmd": "start cmd"
}
def open_app(app_name):
    """Opens an application using a predefined command."""
    if app_name in APP_COMMANDS:
        speakModule(f"Opening {app_name}")
        os.system(APP_COMMANDS[app_name])
    else:
        speakModule(f"Sorry Yuki, I don't know how to open {app_name}.")

def close_app(app_name):
    if app_name in APP_COMMANDS:
        speakModule(f"Closing {app_name}")
        process_name = APP_COMMANDS[app_name].replace("start ", "")
        os.system(f"taskkill /f /im {process_name}")
    else:
        speakModule(f"Sorry Yuki, I don't know how to close {app_name}.")