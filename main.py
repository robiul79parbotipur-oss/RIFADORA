from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (1, 0.92, 0.95, 1)

class Rifdora(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=10, spacing=10)

        header = Label(
            text="[b]❤️ RIFDORA[/b]\nRidwan & Rifa",
            markup=True,
            size_hint_y=0.15,
            color=(0.75, 0, 0.2, 1)
        )
        root.add_widget(header)

        self.chat = BoxLayout(
            orientation="vertical",
            spacing=8,
            size_hint_y=None
        )
        self.chat.bind(minimum_height=self.chat.setter("height"))

        from kivy.uix.scrollview import ScrollView
        scroll = ScrollView()
        scroll.add_widget(self.chat)
        root.add_widget(scroll)

        bottom = BoxLayout(size_hint_y=0.12, spacing=5)

        self.message = TextInput(
            hint_text="Write a message...",
            multiline=False
        )
        send = Button(
            text="SEND",
            background_color=(0.8, 0, 0.2, 1)
        )
        send.bind(on_press=self.send_message)

        bottom.add_widget(self.message)
        bottom.add_widget(send)
        root.add_widget(bottom)

        return root

    def send_message(self, instance):
        text = self.message.text.strip()
        if text:
            self.chat.add_widget(
                Label(
                    text=text,
                    size_hint_y=None,
                    height=45,
                    color=(0.5, 0, 0.15, 1)
                )
            )
            self.message.text = ""

Rifdora().run()
