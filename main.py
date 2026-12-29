from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class AzizTrader(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=20
        )

        layout.add_widget(Label(
            text="AZIZ AI TRADER",
            font_size=30,
            bold=True
        ))

        layout.add_widget(Label(
            text="Welcome to your AI Trading Assistant",
            font_size=17
        ))

        layout.add_widget(Button(
            text="CONNECT MT5",
            size_hint=(1, 0.2)
        ))

        layout.add_widget(Button(
            text="START TRADING",
            size_hint=(1, 0.2)
        ))

        layout.add_widget(Label(
            text="Status: Waiting for connection"
        ))

        return layout

AzizTrader().run()
