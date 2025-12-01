import speech_recognition as sr
import pyttsx3
from datetime import datetime

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("???? Speak now...")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            print("Could not understand.")
        except sr.RequestError as e:
            print(f"API Error: {e}")
    return ""

def respond_to_command(command):
    if "hello" in command:
        speak("Hi there! What's your name?")
        name = get_audio()
        speak(f"Nice to meet you, {name}!")
        speak("How can I assist you today?")
    elif "your name" in command:
        speak("I am your Python voice assistant.")
    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
    elif "exit" in command or "quit" in command or "stop" in command:
        speak("Goodbye!")
        return False
    elif "math" in command or "equation" in command or "calculate" in command:
        speak("Sure, I can help with math. What is the equation?")
        equation = get_audio()
        try:
            numbers = []
            for word in equation:
                if word.isdigit():
                    numbers.append(int(word))
            if "+" in equation:
                result = sum(numbers)
            elif "-" in equation:
                result = numbers[0] - sum(numbers[1:])
            elif "*" in equation:
                result = 1
                for num in numbers:
                    result *= num
            elif "/" in equation:
                first = numbers[0]
                result = first / numbers[1]
            speak(f"The result is {result}")
        except Exception as e:
            speak("Sorry, I couldn't compute that equation.")
    elif "thank" in command:
        speak("You're welcome! I am glad to have been able to help.")
    else:
        speak("I'm not sure how to help with that.")
    return True

def main():
    speak("Voice assistant activated. Say something!")
    while True:
        command = get_audio()
        if command and not respond_to_command(command):
            break

if __name__ == "__main__":
    print("Here are some options that the assistant can help you with:")
    print("- Say 'hello' to get a greeting.")
    print("- Ask for the current time by saying 'what's the time?'.")
    print("- Ask for the assistant's name by saying 'what's your name?'.")
    print("- Say 'math' to get help with math equations.")
    print("- Say 'exit', 'quit', or 'stop' to end the session.")
    main()