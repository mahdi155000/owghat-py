from kivy.app import App
from kivy.uix.label import Label
from Asset import prayer



class Main(App):
    def build(self):
        # return Label(text="Hello World!")
        return Label(text=str(prayer.find_now_prayer()))


Main().run()