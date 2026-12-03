import tkinter as tk
import datetime
import webbrowser
from urllib.parse import quote_plus


def respond(message):
    output.config(state="normal")
    output.insert(tk.END, "JARVIS: " + message + "\n\n")
    output.see(tk.END)
    output.config(state="disabled")


def process_command(event=None):
    command = entry.get().strip().lower()
    entry.delete(0, tk.END)

    if not command:
        return

    if command in ("hello", "hi"):
        respond("Hello! How can I help you?")

    elif command == "time":
        respond(datetime.datetime.now().strftime("%I:%M %p"))

    elif command == "date":
        respond(datetime.datetime.now().strftime("%d %B %Y"))

    elif command == "open google":
        respond("Opening Google.")
        webbrowser.open("https://www.google.com")

    elif command == "open youtube":
        respond("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    elif command.startswith("search "):
        query = command[7:]
        respond("Searching for " + query)
        webbrowser.open(
            "https://www.google.com/search?q=" + quote_plus(query)
        )

    elif command in ("exit", "quit"):
        root.destroy()

    else:
        respond("Sorry, I did not understand that command.")


root = tk.Tk()
root.title("JARVIS AI 1.0")
root.geometry("390x640")
root.configure(bg="#071321")

title = tk.Label(
    root,
    text="J.A.R.V.I.S",
    font=("Arial", 30, "bold"),
    fg="#00E5FF",
    bg="#071321"
)
title.pack(pady=25)

status = tk.Label(
    root,
    text="SYSTEM ONLINE",
    font=("Arial", 12),
    fg="#00FF99",
    bg="#071321"
)
status.pack()

output = tk.Text(
    root,
    height=18,
    bg="#102538",
    fg="white",
    font=("Arial", 12),
    wrap="word",
    state="disabled"
)
output.pack(padx=15, pady=20, fill="both", expand=True)

entry = tk.Entry(
    root,
    font=("Arial", 14),
    bg="#18354A",
    fg="white",
    insertbackground="white"
)
entry.pack(padx=15, pady=10, fill="x")
entry.bind("<Return>", process_command)

send_button = tk.Button(
    root,
    text="SEND COMMAND",
    command=process_command,
    bg="#00E5FF",
    fg="black",
    font=("Arial", 12, "bold")
)
send_button.pack(pady=10)

respond("System activated. How can I help you?")

root.mainloop()