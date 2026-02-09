import requests
from datetime import datetime

# --- Configuration ---
# Coordinates for Brampton, Ontario (43.7315° N, 79.7624° W)
LATITUDE = 43.7315
LONGITUDE = -79.7624
TIMEZONE = "America/Toronto"

# --- Mechatronics Logic ---
# These are the thresholds for "Activity Conditions"
# This mimics sensor data processing (Hardware -> Software -> Decision)
IDEAL_TEMP_MIN = 15.0  # Celsius
IDEAL_TEMP_MAX = 25.0  # Celsius
MAX_WIND_SPEED = 20.0  # km/h
RAIN_TOLERANCE = 0.0   # mm

def fetch_weather_data():
    """Fetches real-time weather data from the Open-Meteo API (No key required)."""
    url = f"https://api.open-meteo.com/v1/forecast?latitude={LATITUDE}&longitude={LONGITUDE}&current=temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m&timezone={TIMEZONE}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()  # Check for HTTP errors
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

def analyze_conditions(current_weather):
    """Analyzes the raw data to make a decision."""
    temp = current_weather['temperature_2m']
    wind = current_weather['wind_speed_10m']
    precip = current_weather['precipitation']
    humidity = current_weather['relative_humidity_2m']
    
    print("\n--- Current Conditions in Brampton ---")
    print(f"🌡️  Temperature: {temp}°C")
    print(f"💧 Humidity:    {humidity}%")
    print(f"💨 Wind Speed:  {wind} km/h")
    print(f"🌧️  Rain:        {precip} mm")
    print("--------------------------------------")

    # Decision Logic (The "Brain" of the system)
    reasons = []
    
    if not (IDEAL_TEMP_MIN <= temp <= IDEAL_TEMP_MAX):
        reasons.append(f"Temperature is outside ideal range ({IDEAL_TEMP_MIN}-{IDEAL_TEMP_MAX}°C).")
    
    if wind > MAX_WIND_SPEED:
        reasons.append(f"Wind is too strong (> {MAX_WIND_SPEED} km/h).")
    
    if precip > RAIN_TOLERANCE:
        reasons.append("It is currently raining.")

    # Final Verdict
    if not reasons:
        return "✅ PERFECT CONDITIONS: Go for a run or bike ride!"
    else:
        return "❌ NOT IDEAL:\n" + "\n".join([f"   - {r}" for r in reasons])

def main():
    print(f"Fetching weather data for coordinates: {LATITUDE}, {LONGITUDE}...")
    data = fetch_weather_data()
    
    if data and 'current' in data:
        verdict = analyze_conditions(data['current'])
        print(f"\n📢 SYSTEM VERDICT: {verdict}\n")
    else:
        print("Failed to retrieve weather data.")

if __name__ == "__main__":
    main()
