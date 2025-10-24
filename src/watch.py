from textual import on
from textual.app import ComposeResult
from textual.containers import HorizontalGroup
from textual.message import Message
from textual.widgets import  Button, Header
from .time_display import TimeDisplay

class Stopwatch(HorizontalGroup):
    """A stopwatch widget."""

    class Started(Message):
        """Posted when the stopwatch starts."""
        def __init__(self):
            super().__init__()

    class Stopped(Message):
        """Posted when the stopwatch stops."""
        def __init__(self):
            super().__init__()

    @on(Button.Pressed, "#start")
    def start_stopwatch(self):
        self.post_message(self.Started())
        self.add_class("started")
        time_display = self.query_one(TimeDisplay)
        time_display.start()
    
    @on(Button.Pressed, "#stop")
    def stop_stopwatch(self):
        self.post_message(self.Stopped())
        time_display = self.query_one(TimeDisplay)
        time_display.stop()
        self.remove_class("started")
    
    @on(Button.Pressed, "#reset")
    def reset_stopwatch(self):
        time_display = self.query_one(TimeDisplay)
        time_display.reset()
    
    def compose(self) -> ComposeResult:
        """Create child widgets of a stopwatch."""
        yield Button("Start", id="start", variant="success")
        yield Button("Stop", id="stop", variant="error")
        yield TimeDisplay("00:00:00.00")
        yield Button("Reset", id="reset")
