from app.core.http_client import get_client


class WeatherService:
    async def get_weather(self, lat: float, lon: float):
        client = await get_client()
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "daily": "temperature_2m_max,precipitation_probability_max",
            "timezone": "auto"
        }
        res = await client.get(url, params=params)
        res.raise_for_status()
        data = res.json()["daily"]
        avg_temp = sum(data["temperature_2m_max"]) / len(data["temperature_2m_max"])
        rain = max(data["precipitation_probability_max"])
        return {
            "avg_temp": round(avg_temp, 1),
            "rain_probability": rain
        }