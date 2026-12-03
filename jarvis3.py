

import webbrowser
from datetime import datetime

try:
    import pyttsx3
    speaker = pyttsx3.init()
except (ImportError, OSError, RuntimeError) as error:
    speaker = None
    print(f"Spoken replies are unavailable ({error}). Replies will appear here.")


import subprocess


def speak(message):
    print(f"Jarvis: {message}", flush=True)

    script = """
    $ErrorActionPreference = 'Stop'
    Add-Type -AssemblyName System.Speech
    $reader = [IO.StreamReader]::new([Console]::OpenStandardInput(), [Text.Encoding]::UTF8)
    $voice = [System.Speech.Synthesis.SpeechSynthesizer]::new()

    try {
        $voice.Speak($reader.ReadToEnd())
    } finally {
        $voice.Dispose()
        $reader.Dispose()
    }
    """

    try:
        subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
            input=str(message).encode("utf-8"),
            creationflags=subprocess.CREATE_NO_WINDOW,
            check=True,
        )
    except OSError as error:
        print(f"Could not start Windows PowerShell: {error}")
    except subprocess.CalledProcessError:
        print("Voice playback failed. Check your Windows voice and sound output.")
def listen_once():
    try:
        import sounddevice as sd
        import speech_recognition as sr
    except (ImportError, OSError):
        print('For microphone input, run: py -m pip install sounddevice "SpeechRecognition>=3.14"')
        return ""

    try:
        rate = int(sd.query_devices(kind="input")["default_samplerate"])
        with sd.RawInputStream(samplerate=rate, channels=1, dtype="int16") as mic:
            print("Speak now. Listening for four seconds...", flush=True)
            samples, _ = mic.read(4 * rate)

        audio = sr.AudioData(bytes(samples), rate, 2)
        recognizer = sr.Recognizer()
        recognizer.operation_timeout = 10
        words = recognizer.recognize_google(
            audio,
            language="en-IN",
            endpoint="https://www.google.com/speech-api/v2/recognize",
        )
        print("You said:", words)
        return words

    except sr.UnknownValueError:
        print("I didn't catch that. Press Enter to try again.")
    except sr.RequestError:
        print("Google speech recognition is unavailable. You can type your command.")
    except (sd.PortAudioError, OSError) as error:
        print(f"Voice input is unavailable ({error}). You can type your command.")
    return ""


def open_website(name, url):
    if webbrowser.open_new_tab(url):
        speak(f"Opening {name}.")
    else:
        print(url)
        speak(f"You can open {name} using the link on your screen.")


commands = "Try hello, time, open Google, open YouTube, or exit."
speak("Jarvis 3.0 is ready!")
print(commands)
print("Type a command, or press Enter to send a four-second voice clip to Google.")

while True:
    try:
        words =listen_once() or input("\nYou: ").strip()
    except (KeyboardInterrupt, EOFError):
        words = "exit"

    if not words:
        continue

    command = words.lower().strip(" .?!")

    if command == "hello":
        speak("Hello! How can I help you?")
    elif command in ("time", "what time is it"):
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"It is {current_time}.")
    elif command == "open google":
        open_website("Google", "https://www.google.com")
    elif command == "open youtube":
        open_website("YouTube", "https://www.youtube.com")
    elif command in ("exit", "goodbye"):
        speak("Goodbye!")
        break
    else:
        speak(commands)