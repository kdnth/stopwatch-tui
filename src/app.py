from textual.app import App, ComposeResult
from textual.containers import VerticalScroll
from textual.widgets import Header, Footer
from .watch import Stopwatch

class StopwatchApp(App):
    """Textual app example."""
    CSS_PATH = "app.tcss"

    # BINDINGS is a list of tuples that binds keys to actions in the app.
    # (key, action, short description)
    BINDINGS = [
        ("d", "toggle_dark", "Toggle dark mode"),
        ]

    # compose constructs the user interface with widgets.
    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        yield Header()
        yield Footer()
        yield Stopwatch()

    # action_toggle_dark defines an action method. The BINDINGS list tells Textual to run this action when the user hits the D key.
    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        self.theme = (
            "textual-dark" if self.theme == "textual-light" else "textual-light"
        )

    def on_stopwatch_started(self, message: Stopwatch.Started) -> None:
        header = self.query_one(Header)
        footer = self.query_one(Footer)
        header.add_class("started")
        footer.add_class("started")
    
    def on_stopwatch_stopped(self, message: Stopwatch.Stopped) -> None:
        header = self.query_one(Header)
        footer = self.query_one(Footer)
        header.remove_class("started")
        footer.remove_class("started")