# Save this file as jarvis.py in VS Code (Ctrl+S).
# In the VS Code terminal, type py jarvis.py and press Enter.

import webbrowser
from datetime import datetime


def open_website(name, url):
    if webbrowser.open_new_tab(url):
        print(f"Jarvis: Opening {name}.")
    else:
        print(f"Jarvis: You can open {url} in your browser.")


commands = "hello | time | open google | open youtube | exit"
print("Jarvis is ready!")
print("Commands:", commands)

while True:
    command = input("\nYou: ").strip().lower()

    if command == "hello":
        print("Jarvis: Hello! How can I help you?")

    elif command == "time":
        current_time = datetime.now().strftime("%I:%M %p")
        print(f"Jarvis: It is {current_time}.")

    elif command == "open google":
        open_website("Google", "https://www.google.com")

    elif command == "open youtube":
        open_website("YouTube", "https://www.youtube.com")

    elif command == "exit":
        print("Jarvis: Goodbye!")
        break

    else:
        print("Jarvis: Try one of these commands:", commands)