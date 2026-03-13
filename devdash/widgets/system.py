"""System stats widget - CPU, memory, disk usage."""

from __future__ import annotations

import psutil
from textual.reactive import reactive
from textual.widgets import Static


class SystemStats(Static):
    """Widget that displays system statistics."""

    cpu_percent: reactive[float] = reactive(0.0)
    mem_percent: reactive[float] = reactive(0.0)

    def on_mount(self) -> None:
        self.set_interval(2.0, self.refresh_stats)
        self.refresh_stats()

    def refresh_stats(self) -> None:
        self.cpu_percent = psutil.cpu_percent(interval=None)
        self.mem_percent = psutil.virtual_memory().percent
        self.update(self._render_stats())

    def _render_stats(self) -> str:
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage("/")

        mem_used_gb = mem.used / (1024**3)
        mem_total_gb = mem.total / (1024**3)
        disk_used_gb = disk.used / (1024**3)
        disk_total_gb = disk.total / (1024**3)

        cpu_bar = self._progress_bar(self.cpu_percent)
        mem_bar = self._progress_bar(self.mem_percent)
        disk_bar = self._progress_bar(disk.percent)

        return (
            f"[bold cyan]⚡ System[/]\n\n"
            f"  CPU   {cpu_bar} {self.cpu_percent:5.1f}%\n"
            f"  MEM   {mem_bar} {mem_used_gb:.1f}/{mem_total_gb:.1f} GB\n"
            f"  DISK  {disk_bar} {disk_used_gb:.0f}/{disk_total_gb:.0f} GB"
        )

    @staticmethod
    def _progress_bar(percent: float, width: int = 20) -> str:
        filled = int(width * percent / 100)
        empty = width - filled

        if percent > 80:
            color = "red"
        elif percent > 50:
            color = "yellow"
        else:
            color = "green"

        return f"[{color}]{'█' * filled}{'░' * empty}[/]"
