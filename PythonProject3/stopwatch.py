from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock

class StopwatchApp(App):
    def build(self):
        self.is_running = False
        self.start_time = 0.0
        return super().build()

    def start_stopwatch(self, instance):
        if not self.is_running:
            self.is_running = True
            if self.start_time == 0.0:
                self.start_time = Clock.get_boottime()

            self.root.ids.start_button.text = "Continuar"
            self.event = Clock.schedule_interval(self.update_time, 1)

    def pause_stopwatch(self, instance):
        if self.is_running:
            self.is_running = False
            Clock.unschedule(self.event)
            self.root.ids.start_button.text = "Iniciar"

    def reset_stopwatch(self, instance):
        self.pause_stopwatch(instance)
        self.root.ids.time_label.text = "00:00:00"
        self.start_time = 0.0
        self.root.ids.start_button.text = "Iniciar"

    def update_time(self, dt):
        if self.is_running:
            elapsed_seconds = Clock.get_boottime() - self.start_time
            hours = int(elapsed_seconds // 3600)
            minutes = int((elapsed_seconds % 3600) // 60)
            seconds = int(elapsed_seconds % 60)
            self.root.ids.time_label.text = f"{hours:02}:{minutes:02}:{seconds:02}"

if __name__ == '__main__':
    StopwatchApp().run()