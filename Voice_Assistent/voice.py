
import speech_recognition as sr
import pyttsx3

from brain import ask_ai

engine = pyttsx3.init()

engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)


# Assistant speaks
def speak(text):
    engine.say(text)
    engine.runAndWait()


# Speech Recognition
recognizer = sr.Recognizer()


with sr.Microphone() as source:

    recognizer.adjust_for_ambient_noise(source, duration=1)

    while True:

        print("\nListening... Speak now!")

        try:

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

            text = recognizer.recognize_google(audio)

            print("You said:", text)

            if text.lower() in ["stop", "exit", "quit"]:
                print("Assistant Stopped!")
                speak("Goodbye!")
                break

            # Send question to AI
            print("Thinking...")

            answer = ask_ai(text)

            print("AI:", answer)

            # AI answer in voice
            speak(answer)


        except sr.UnknownValueError:

            print("Sorry, I could not understand your voice.")


        except sr.RequestError:

            print("Speech Recognition service error.")


        except sr.WaitTimeoutError:

            print("No voice detected. Try again!")


        except Exception as e:

            print("Error:", e)
