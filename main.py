import random
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.slider import Slider
from kivy.uix.spinner import Spinner
from kivy.graphics import Color, Line

Window.clearcolor = (0, 0, 0, 1)


class MyPaintWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.line_width = 3
        self.eraser_mode = False
        self.shape_type = 'Line' 

    def set_line_width(self, slider, value):
        self.line_width = float(value)

    def set_shape_type(self, spinner, text):
        self.shape_type = text

    def set_eraser(self, flag: bool):
        self.eraser_mode = bool(flag)

    def clear_canvas(self, *args):
        self.canvas.clear()

    def on_touch_down(self, touch):
        if hasattr(touch, "button") and str(touch.button).startswith("scroll"):
            return

        x0, y0 = touch.x, touch.y

        if self.eraser_mode:
            r, g, b = 0, 0, 0
        else:
            r, g, b = random.random(), random.random(), random.random()

        with self.canvas:
            color_inst = Color(r, g, b)
            if self.shape_type == 'Line':
                shape = Line(points=(x0, y0), width=self.line_width)
            elif self.shape_type == 'Rectangle':
                shape = Line(rectangle=(x0, y0, 1, 1), width=self.line_width)
            elif self.shape_type == 'Triangle':
                shape = Line(points=(x0, y0, x0, y0, x0, y0), close=True, width=self.line_width)
            else:
                shape = Line(points=(x0, y0), width=self.line_width)

        touch.ud['start'] = (x0, y0)
        touch.ud['shape'] = shape
        touch.ud['color'] = color_inst

    def on_touch_move(self, touch):
        if 'shape' not in touch.ud:
            return

        shape = touch.ud['shape']
        sx, sy = touch.ud['start']

        try:
            shape.width = self.line_width
        except Exception:
            pass

        if self.shape_type == 'Line':
            shape.points += [touch.x, touch.y]

        elif self.shape_type == 'Rectangle':
            x = min(sx, touch.x)
            y = min(sy, touch.y)
            w = abs(touch.x - sx)
            h = abs(touch.y - sy)
            
            shape.rectangle = (x, y, w, h)

        elif self.shape_type == 'Triangle':
            
            pts = [sx, sy, touch.x, sy, touch.x, touch.y]
            shape.points = pts
            shape.close = True  
    def on_touch_up(self, touch):
        if 'shape' in touch.ud:
            try:
                touch.ud['shape'].width = self.line_width
            except Exception:
                pass


class MyPaintApp(App):
    def build(self):
        root = BoxLayout(orientation='vertical')
        self.painter = MyPaintWidget()

        controls = BoxLayout(size_hint_y=0.12, spacing=6, padding=6)

        clear_btn = Button(text='Limpar')
        clear_btn.bind(on_release=lambda inst: self.painter.clear_canvas())

        pen_btn = Button(text='Caneta')
        pen_btn.bind(on_release=lambda inst: self.painter.set_eraser(False))

        eraser_btn = Button(text='Borracha')
        eraser_btn.bind(on_release=lambda inst: self.painter.set_eraser(True))

        shape_spinner = Spinner(
            text='Line',
            values=['Line', 'Rectangle', 'Triangle'],
            size_hint_x=0.25
        )
        shape_spinner.bind(text=self.painter.set_shape_type)

        width_slider = Slider(min=1, max=40, value=self.painter.line_width)
        width_slider.bind(value=self.painter.set_line_width)

        controls.add_widget(clear_btn)
        controls.add_widget(pen_btn)
        controls.add_widget(eraser_btn)
        controls.add_widget(shape_spinner)
        controls.add_widget(width_slider)

        root.add_widget(self.painter)
        root.add_widget(controls)
        return root


if __name__ == '__main__':
    MyPaintApp().run()
