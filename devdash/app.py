"""Main devdash application."""

from __future__ import annotations

from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal
from textual.widgets import Footer, Header

from devdash.widgets.clock import ClockWidget
from devdash.widgets.system import SystemStats
from devdash.widgets.weather import WeatherWidget


class DevDash(App):
    """A beautiful developer dashboard for your terminal."""

    CSS = """
    Screen {
        layout: grid;
        grid-size: 2 2;
        grid-gutter: 1;
        padding: 1;
    }

    .widget-box {
        border: round $accent;
        padding: 1 2;
        height: 100%;
    }

    #clock {
        column-span: 1;
    }

    #system {
        column-span: 1;
    }

    #weather {
        column-span: 1;
    }

    #placeholder-1 {
        column-span: 1;
    }
    """

    TITLE = "devdash"
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("r", "refresh", "Refresh"),
    ]

    def compose(self) -> ComposeResult:
        yield Header()
        yield ClockWidget(id="clock", classes="widget-box")
        yield SystemStats(id="system", classes="widget-box")
        yield WeatherWidget(id="weather", classes="widget-box")
        yield Container(id="placeholder-1", classes="widget-box")
        yield Footer()

    def action_refresh(self) -> None:
        for widget in self.query(SystemStats):
            widget.refresh_stats()
        for widget in self.query(ClockWidget):
            widget.refresh_clock()


def main() -> None:
    app = DevDash()
    app.run()


if __name__ == "__main__":
    main()
