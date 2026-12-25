from pathlib import Path

import pandas as pd
import requests

url = "https://archive-api.open-meteo.com/v1/archive"
params = {
    "latitude": 26.05942,
    "longitude": 119.198,
    "start_date": "2024-01-01",
    "end_date": "2024-12-31",
    "timezone": "Asia/Shanghai",
    "hourly": [
        "temperature_2m", "relative_humidity_2m", "apparent_temperature",
        "precipitation", "weather_code", "cloud_cover", "wind_speed_10m",
        "wind_direction_10m", "shortwave_radiation_instant", "is_day"
    ],
    "daily": [
        "temperature_2m_mean", "temperature_2m_max", "temperature_2m_min",
        "precipitation_sum", "sunshine_duration"
    ]
}

response = requests.get(url, params=params, timeout=60)
response.raise_for_status()
data = response.json()

hourly = pd.DataFrame(data["hourly"])
hourly.rename(columns={"cloud_cover": "cloud_cover_total"}, inplace=True)
daily = pd.DataFrame(data["daily"])

path = Path(__file__).parent
hourly.to_csv(path / "hourly.csv", index=False)
daily.to_csv(path / "daily.csv", index=False)
print(f"逐小时数据{len(hourly)}条，每日数据{len(daily)}条")
