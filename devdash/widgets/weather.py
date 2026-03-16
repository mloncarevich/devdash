"""Weather widget using wttr.in API (no API key needed)."""

from __future__ import annotations

import httpx
from textual.widgets import Static


class WeatherWidget(Static):
    """Widget that displays current weather."""

    def on_mount(self) -> None:
        self.loading = True
        self.update("[bold cyan]🌤️ Weather[/]\n\n  Loading...")
        self.set_interval(600.0, self.refresh_weather)
        self.call_later(self.refresh_weather)

    async def refresh_weather(self) -> None:
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(
                    "https://wttr.in/?format=j1",
                    headers={"Accept": "application/json"},
                )
                response.raise_for_status()
                data = response.json()

            current = data["current_condition"][0]
            area = data["nearest_area"][0]

            city = area["areaName"][0]["value"]
            country = area["country"][0]["value"]
            temp_c = current["temp_C"]
            feels_like = current["FeelsLikeC"]
            desc = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]
            wind_kmph = current["windspeedKmph"]
            wind_dir = current["winddir16Point"]

            icon = self._weather_icon(desc)

            self.update(
                f"[bold cyan]🌤️ Weather[/]\n\n"
                f"  {icon} [bold white]{desc}[/]\n"
                f"  📍 {city}, {country}\n\n"
                f"  🌡️  {temp_c}°C (feels {feels_like}°C)\n"
                f"  💧 Humidity: {humidity}%\n"
                f"  💨 Wind: {wind_kmph} km/h {wind_dir}"
            )

        except Exception:
            self.update(
                "[bold cyan]🌤️ Weather[/]\n\n"
                "  [dim]Could not fetch weather data.\n"
                "  Check your connection.[/]"
            )

    @staticmethod
    def _weather_icon(description: str) -> str:
        desc = description.lower()
        if "sun" in desc or "clear" in desc:
            return "☀️"
        if "cloud" in desc or "overcast" in desc:
            return "☁️"
        if "rain" in desc or "drizzle" in desc:
            return "🌧️"
        if "snow" in desc:
            return "❄️"
        if "thunder" in desc or "storm" in desc:
            return "⛈️"
        if "fog" in desc or "mist" in desc:
            return "🌫️"
        if "partly" in desc:
            return "⛅"
        return "🌤️"
