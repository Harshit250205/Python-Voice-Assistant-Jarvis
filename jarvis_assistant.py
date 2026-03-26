import pyttsx3                   # text-to-speech library
import speech_recognition as sr  # speech recognition library
import webbrowser                # to open web pages
import datetime                  # to get current time
import pyjokes                   # to get jokes
import os                        # to interact with the operating system
import time                      # to add delays if needed
import random
    

    
    # speech to Text
def sptext():
    reconizer= sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        reconizer.adjust_for_ambient_noise(source)
        audio = reconizer.listen(source)
    try:
        print("Recognizing...")
        data = reconizer.recognize_google(audio)
        print(data)
        return data
    
    except sr.UnknownValueError:
        print("Not Understand")
        return None

# while True:       --> when you want to run the assistant continuously, you can uncomment this line and indent the following code accordingly.
#sptext()        #   --> to test the speech recognition function, you can uncomment this line and run the script. It will listen for your voice input and print the recognized text.


    # text to speech

def speechtx(x):
    engine = pyttsx3.init()

    voices = engine.getProperty('voices')
    engine.setProperty('voice', 'com.apple.speech.synthesis.voice.Alex')  # Set the voice (0 for male, 1 for female)
    
    rate = engine.getProperty('rate')
    engine.setProperty('rate', 200)  # Adjust the speech rate (
    engine.setProperty('volume', 0.6) # Set the volume (0.0 to 1.0)
    
    engine.say(x)  # 'x' should be defined with the text you want to convert to speech
    engine.runAndWait()

# speechtx("Hello How Can I help you")  # to test the text-to-speech function, you can uncomment this line and run the script. It will convert the text in variable 'x' to speech and play it through your speakers. Make sure to define 'x' with the desired text before running this line.


activated = False

while True:

    if __name__ == "__main__":

        text = sptext()

        if text is None or text.strip() == "":
            print("Please say something to activate the assistant.")
            speechtx("Please say something to activate the assistant.")
            continue

        if not activated and "hello" in text.lower():
            activated = True
            print("Hello Harshit Jarvis Activating....")
            speechtx("Hello Harshit Jarvis Activating...")

        data1 = text.lower()

        if activated:

            if "exit" in data1 or "ok exit" in data1:  # to exit the assistant, you can say "exit" or "ok exit". This will break the loop and end the program.
                speechtx("Goodbye")
                print("Exiting...")
                break

            elif "your name" in data1:
                name = "My name is Jarvis, I am your personal assistant."
                print(name)
                speechtx(name)

            elif "your age" in data1:
                age = "I am 2 years old."
                print(age)
                speechtx(age)

            elif 'time' in data1:
                time = datetime.datetime.now().strftime("%I:%M %p")
                print("Current time is " + time)
                speechtx("Current time is " + time)

            elif 'date' in data1:
                date = datetime.datetime.now().strftime("%B %d, %Y")
                print("Today's date is " + date)
                speechtx("Today's date is " + date)    

            elif 'joke' in data1:
                joke = pyjokes.get_joke(language='en', category='all')
                print(joke)
                speechtx(joke)

            elif 'youtube' in data1:
                print("Opening YouTube Successfully...")
                speechtx("Opening YouTube Successfully...")
                webbrowser.open("https://www.youtube.com")

            elif 'google' in data1:
                print("Opening Google Successfully...")
                speechtx("Opening Google Successfully...")
                webbrowser.open("https://www.google.com")

            elif 'github' in data1:
                print("Opening GitHub Successfully...")
                speechtx("Opening GitHub Successfully...")
                webbrowser.open("https://www.github.com")

            elif'wikipedia' in data1:
                print("Opening Wikipedia Successfully...")
                speechtx("Opening Wikipedia Successfully...")
                webbrowser.open("https://www.wikipedia.org")

            elif 'song' in data1:
                print("Playing music Successfully...")
                speechtx("Playing music Successfully...")
                webbrowser.open("https://youtu.be/Cp5clRKpN2g?si=ix27NAvgNTVZkBGT")  # This will open a specific song on YouTube. You can change the URL to play a different song.

            elif 'email' in data1:
                print("Opening Email Successfully...")
                speechtx("Opening Email Successfully...")
                webbrowser.open("https://mail.google.com")  # This will open Gmail. You can change the URL to open a different email service.

            elif 'calculator' in data1:
                print("Opening Calculator Successfully...")
                speechtx("Opening Calculator Successfully...")
                os.system("open -a Calculator")  # This command will open the Calculator application on macOS. If you're using a different operating system, you may need to modify this command accordingly.

            elif 'weather' in data1:
                print("Opening Weather Forecast Successfully...")
                speechtx("Opening Weather Forecast Successfully...")
                webbrowser.open("https://www.weather.com")  # This will open the Weather.com website. You can change the URL to open a different weather service.

            elif 'news' in data1:
                print("Opening News Successfully...")
                speechtx("Opening News Successfully...")
                webbrowser.open("https://www.bbc.com/news")  # This will open the BBC News website. You can change the URL to open a different news source.

            elif 'alarm' in data1:
                print("Opening Alarm Clock Successfully...")
                speechtx("Opening Alarm Clock Successfully...")
                os.system("open -a Clock")  # This command will open the Clock application on macOS. If you're using a different operating system, you may need to modify this command accordingly.

            elif 'maps' in data1:
                print("Opening  Maps Successfully...")
                speechtx("Opening Maps Successfully...")
                webbrowser.open("https://www.google.com/maps")  # This will open Google Maps. You can change the URL to open a different mapping service.

            elif 'file explorer' in data1:
                print("Opening File Explorer Successfully...")
                speechtx("Opening File Explorer Successfully...")
                os.system("open .")  # This command will open the current directory in the file explorer on macOS. If you're using a different operating system, you may need to modify this command accordingly.   

            elif 'random number' in data1:
                random_number = random.randint(1, 100)  # Generate a random number between 1 and 100
                print(f"Your random number is: {random_number}")
                speechtx(f"Your random number is: {random_number}")

            elif 'facebook' in data1:
                print("Opening Facebook Successfully...")
                speechtx("Opening Facebook Successfully...")
                webbrowser.open("https://www.facebook.com")  # This will open Facebook. You can change the URL to open a different social media platform.
         
            time.sleep(1)  # In Second Adding a small delay to prevent rapid looping and give the assistant time to process commands.

    else:
        print("I did not understand. Please ask another question.")
        speechtx("I did not understand. Please ask another question.")
        


    