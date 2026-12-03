
import webbrowser
from datetime import datetime
from urllib.parse import quote_plus

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.utils import platform


class JarvisMobile(App):
    def build(self):
        self.title = "Jarvis Mobile"
        if platform == "win":
            Window.size = (390, 640)
        Window.clearcolor = (0.04, 0.07, 0.11, 1)

        screen = BoxLayout(orientation="vertical", padding=dp(20), spacing=dp(12))
        screen.add_widget(Label(
            text="J.A.R.V.I.S", font_size="32sp", bold=True,
            color=(0.35, 0.9, 1, 1), size_hint_y=None, height=dp(66),
        ))

        self.reply = Label(
            text="Jarvis is ready!", font_size="20sp",
            halign="center", valign="middle",
        )
        self.reply.bind(size=self.reply.setter("text_size"))
        screen.add_widget(self.reply)

        self.entry = TextInput(
            hint_text="Type a command, e.g. time", multiline=False,
            font_size="18sp", size_hint_y=None, height=dp(52),
            padding=[dp(12), dp(10)],
        )
        self.entry.bind(on_text_validate=self.process)
        screen.add_widget(self.entry)

        for caption, action, color in (
            ("SEND COMMAND", self.process, (0.03, 0.40, 0.53, 1)),
            ("MICROPHONE", self.microphone, (0.16, 0.21, 0.28, 1)),
        ):
            button = Button(
                text=caption, font_size="16sp", size_hint_y=None, height=dp(48),
                background_normal="", background_color=color,
            )
            button.bind(on_release=action)
            screen.add_widget(button)

        return screen

    def process(self, _widget):
        text = " ".join(self.entry.text.split())
        self.entry.text = ""
        command = text.lower()

        if not command:
            self.reply.text = "Type a command first. Try hello or time."
        elif command in ("hello", "hi"):
            self.reply.text = "Hello! How can I help you?"
        elif command in ("time", "what time is it", "what time is it?"):
            self.reply.text = datetime.now().strftime("It is %I:%M %p.")
        elif command == "date":
            self.reply.text = datetime.now().strftime("Today is %A, %d %B %Y.")
        elif command == "open google":
            self.open_link("https://www.google.com", "Opening Google.")
        elif command == "open youtube":
            self.open_link("https://www.youtube.com", "Opening YouTube.")
        elif command == "search":
            self.reply.text = "Add a topic after search. Try: search LoRa basics"
        elif command.startswith("search "):
            topic = text.split(" ", 1)[1]
            url = "https://www.google.com/search?q=" + quote_plus(topic)
            self.open_link(url, f"Searching Google for {topic}.")
        elif command == "exit":
            self.stop()
        else:
            self.reply.text = (
                "Try hello, time, date, open Google, open YouTube, "
                "search followed by a topic, or exit."
            )

    def open_link(self, url, message):
        try:
            opened = webbrowser.open(url, new=2)
        except (OSError, webbrowser.Error):
            opened = False

        self.reply.text = message if opened else f"Open this link in your browser:\n{url}"

    def microphone(self, _widget):
        self.reply.text = "Voice support coming next. Type your command below."

    def on_pause(self):
        return True


if __name__ == "__main__":
    JarvisMobile().run()