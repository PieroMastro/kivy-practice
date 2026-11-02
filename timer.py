from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.properties import BooleanProperty, NumericProperty

class Timer(Label):
    # Propiedades controladas de Kivy
    seconds = NumericProperty(0)
    done = BooleanProperty(False)

    def __init__(self, seconds, **kwargs):
        super().__init__(**kwargs)
        self.seconds = seconds
        self.text = f"Tiempo restante: {int(self.seconds)} segundos"

    def start(self):
        # Clock.schedule_interval ejecuta la función 'update' cada 1 segundo
        Clock.schedule_interval(self.update, 1)

    def update(self, dt):
        if self.seconds > 0:
            self.seconds -= 1
            self.text = f"Tiempo restante: {int(self.seconds)} segundos"
        
        if self.seconds <= 0:
            self.text = "¡Tiempo terminado!"
            self.done = True  # Cambiamos la propiedad a True al finalizar
            return False      # Retornar False detiene automáticamente el Clock