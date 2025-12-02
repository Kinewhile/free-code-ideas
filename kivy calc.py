from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.utils import get_color_from_hex
from kivy.core.window import Window

Window.clearcolor = get_color_from_hex("#0A0A0A")

KV = '''
<NeonButton@Button>:
    font_size: 28
    bold: True
    background_normal: ''
    background_color: 0, 0, 0, 0
    color: 0, 1, 1, 1
    canvas.before:
        Color:
            rgba: 0, 1, 1, 0.15
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [20]
        Color:
            rgba: 0, 1, 1, 1 if self.state == 'down' else 0.4
        Line:
            width: 2
            rounded_rectangle: [self.x, self.y, self.width, self.height, 20]

<CalculatorScreen>:
    orientation: 'vertical'
    padding: 15
    spacing: 10

    canvas.before:
        Color:
            rgba: 0.05, 0.05, 0.05, 1
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        size_hint_y: 0.3
        Label:
            id: display
            text: root.display_text
            font_size: 48
            color: 0, 1, 1, 1
            halign: 'right'
            valign: 'middle'
            text_size: self.size

    GridLayout:
        cols: 4
        rows: 5
        spacing: 10
        NeonButton:
            text: '7'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '8'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '9'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '/'
            on_release: root.add_text(self.text)

        NeonButton:
            text: '4'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '5'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '6'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '*'
            on_release: root.add_text(self.text)

        NeonButton:
            text: '1'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '2'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '3'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '-'
            on_release: root.add_text(self.text)

        NeonButton:
            text: 'C'
            on_release: root.clear_display()
        NeonButton:
            text: '0'
            on_release: root.add_text(self.text)
        NeonButton:
            text: '='
            on_release: root.calculate()
        NeonButton:
            text: '+'
            on_release: root.add_text(self.text)
'''

class CalculatorScreen(BoxLayout):
    display_text = "0"

    def add_text(self, text):
        if self.display_text == "0":
            self.display_text = text
        else:
            self.display_text += text
        self.ids.display.text = self.display_text

    def clear_display(self):
        self.display_text = "0"
        self.ids.display.text = self.display_text

    def calculate(self):
        try:
            self.display_text = str(eval(self.display_text))
        except:
            self.display_text = "Error"
        self.ids.display.text = self.display_text


class NeonCalculatorApp(App):
    def build(self):
        Builder.load_string(KV)
        return CalculatorScreen()


if __name__ == "__main__":
    NeonCalculatorApp().run()
