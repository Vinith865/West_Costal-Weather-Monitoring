# West Coastal Weather Monitoring System

A real-time coastal weather monitoring system using IoT sensors for continuous environmental data collection and remote analysis.

## Features
- Real-time temperature, humidity, wind speed, and pressure monitoring
- Remote data transmission via MQTT / HTTP
- Data logging for safety and forecasting
- Alert thresholds for extreme conditions

## Hardware
- ESP32 / Raspberry Pi
- DHT22 (temperature & humidity)
- BMP280 (barometric pressure)
- Anemometer (wind speed)
- Rain gauge sensor

## Setup
```bash
pip install -r requirements.txt
# Configure MQTT broker in config.json
python station.py
```

## Data Flow
```
Sensors --> ESP32 --> MQTT Broker --> Dashboard / Database
```
