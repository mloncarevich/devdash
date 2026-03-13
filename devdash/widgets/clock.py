"""Clock and uptime widget."""

from __future__ import annotations

from datetime import datetime

import psutil
from textual.widgets import Static


class ClockWidget(Static):
    """Widget that displays current time and system uptime."""

    def on_mount(self) -> None:
        self.set_interval(1.0, self.refresh_clock)
        self.refresh_clock()

    def refresh_clock(self) -> None:
        self.update(self._render_clock())

    def _render_clock(self) -> str:
        now = datetime.now()
        time_str = now.strftime("%H:%M:%S")
        date_str = now.strftime("%A, %B %d, %Y")

        boot_time = datetime.fromtimestamp(psutil.boot_time())
        uptime = now - boot_time
        hours, remainder = divmod(int(uptime.total_seconds()), 3600)
        minutes, _ = divmod(remainder, 60)

        return (
            f"[bold cyan]🕐 Clock[/]\n\n"
            f"  [bold white]{time_str}[/]\n"
            f"  [dim]{date_str}[/]\n\n"
            f"  Uptime: {hours}h {minutes}m"
        )
