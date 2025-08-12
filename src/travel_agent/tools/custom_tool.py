import requests
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
from datetime import datetime, timedelta

class WeatherToolInput(BaseModel):
    city: str = Field(..., description="City name for the weekend weather forecast.")
    trip_date: str = Field(..., description="Start date of the trip in YYYY-MM-DD format.")

class WeatherTool(BaseTool):
    name: str = "Open-Meteo Weekend Weather Tool"
    description: str = (
        "Gets the Saturday and Sunday weather forecast for a given city using the Open-Meteo API."
    )
    args_schema: Type[BaseModel] = WeatherToolInput

    def _run(self, city: str, trip_date: str) -> str:
        try:
            trip_dt = datetime.strptime(trip_date, "%Y-%m-%d")
        except ValueError:
            return f"Invalid date format: {trip_date}. Please use YYYY-MM-DD."

        # Calculate the Saturday and Sunday of the weekend that includes or follows trip_date
        # If trip_date is Saturday or Sunday, use that weekend
        # Otherwise, find the next Saturday and Sunday
        weekday = trip_dt.weekday()  # Monday=0 ... Sunday=6

        if weekday <= 5:  # Mon-Fri: find upcoming Saturday
            saturday = trip_dt + timedelta(days=(5 - weekday))
        else:
            # If it's Sunday (6), saturday is the previous day (trip_dt - 1)
            saturday = trip_dt - timedelta(days=1)
        sunday = saturday + timedelta(days=1)

        # Get city coordinates
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        geo_resp = requests.get(geo_url)
        geo_data = geo_resp.json()

        if "results" not in geo_data or not geo_data["results"]:
            return f"Could not find location for city: {city}"

        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]

        # Fetch weather forecast for Saturday and Sunday
        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}"
            f"&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,weathercode"
            f"&start_date={saturday.strftime('%Y-%m-%d')}"
            f"&end_date={sunday.strftime('%Y-%m-%d')}"
            f"&timezone=auto"
        )
        weather_resp = requests.get(weather_url)
        weather_data = weather_resp.json()

        days = weather_data.get("daily", {})
        dates = days.get("time", [])
        t_max = days.get("temperature_2m_max", [])
        t_min = days.get("temperature_2m_min", [])
        rain = days.get("precipitation_sum", [])

        if not dates:
            return f"No weather data available for {city} on {saturday.strftime('%Y-%m-%d')} and {sunday.strftime('%Y-%m-%d')}."

        forecast_lines = []
        for i in range(len(dates)):
            forecast_lines.append(
                f"{dates[i]}: High {t_max[i]}°C, Low {t_min[i]}°C, Rain {rain[i]}mm"
            )

        return "\n".join(forecast_lines)
