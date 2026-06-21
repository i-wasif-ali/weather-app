# Weather API Project ☁️

A simple Python command-line application that fetches real-time weather information using WeatherAPI.

## Features
- Get current weather by city
- Temperature and feels-like temperature
- Humidity and wind speed
- API integration
- Error handling

## Technologies
- Python
- Requests
- Python-dotenv
- WeatherAPI

## Installation

Clone repository:

```bash
git clone https://github.com/yourusername/weather-api-project.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env`:

```env
API_KEY=your_key_here
```

Run:

```bash
python main.py
```

## Example Output

```text
========================================
        WEATHER REPORT
========================================
City         : London
Country      : UK
Condition    : Sunny
Temperature  : 28°C
Feels Like   : 30°C
Humidity     : 56%
Wind Speed   : 12 km/h
========================================
```