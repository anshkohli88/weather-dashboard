# Weather Conditions Monitor

This is a Python-based **IoT Simulation** that monitors real-time environmental data for Brampton, Ontario.

Instead of just displaying raw data, this project acts as a **Decision Support System** for outdoor activities (like biking or running). It fetches live data via an API, processes it against user-defined thresholds (simulating sensor inputs), and outputs an actionable "Go/No-Go" decision.

## Features
- Fetches real-time weather data from the **Open-Meteo API** (No API key required).
- Simulates embedded logic: Threshold checks for temperature, wind speed, and precipitation.
- Prints a clear, actionable verdict to the console.

## How to Run

1.  **Install Python** (3.8 or higher).
2.  **Install Dependencies:**
    ```bash
    pip install requests
    ```
3.  **Run the script:**
    ```bash
    python weather_dashboard.py
    ```

## Example Output

```text
Fetching weather data for coordinates: 43.7315, -79.7624...

--- Current Conditions in Brampton ---
🌡️  Temperature: 22.4°C
💧 Humidity:    45%
💨 Wind Speed:  12.5 km/h
🌧️  Rain:        0.0 mm
--------------------------------------

📢 SYSTEM VERDICT: ✅ PERFECT CONDITIONS: Go for a run or bike ride!
```

## Why I Built This
This project demonstrates the core principle of **Mechatronics**: taking raw sensor data (input), processing it with logic (control), and making a decision (actuation/output). While this uses an API instead of a physical sensor, the logic structure is identical to embedded systems like Arduino or ESP32.

## Future Improvements
- [ ] Connect to a physical DHT11 sensor on an Arduino.
- [ ] Send alerts via Discord Webhook or SMS (Twilio).
- [ ] Log data to a SQLite database for historical analysis.
