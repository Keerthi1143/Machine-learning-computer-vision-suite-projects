import speech_recognition as sr

# Initialize the recognizer
r = sr.Recognizer()

# Use the microphone as source for input
with sr.Microphone() as source:
    print("🎙️ Speak now...")
    r.adjust_for_ambient_noise(source)
    audio = r.listen(source)

    try:
        # Recognize speech using Google Speech Recognition
        text = r.recognize_google(audio)
        print("📝 You said:", text)

    except sr.UnknownValueError:
        print("😕 Sorry, could not understand the audio.")
    except sr.RequestError as e:
        print("❌ Could not request results; {0}".format(e))
