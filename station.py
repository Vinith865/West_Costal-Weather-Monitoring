"""
West Coastal Weather Monitoring Station
Reads sensor data and publishes to MQTT broker.
"""

import json
import time
import random  # Replace with actual sensor reads
import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
TOPIC = "weather/coastal/station1"

def read_sensors():
    return {
        "temperature_c": round(random.uniform(22, 35), 2),
        "humidity_pct": round(random.uniform(60, 95), 2),
        "pressure_hpa": round(random.uniform(1005, 1025), 2),
        "wind_speed_kmh": round(random.uniform(5, 60), 2),
        "rainfall_mm": round(random.uniform(0, 20), 2),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    }

def main():
    client = mqtt.Client()
    client.connect(BROKER, 1883)
    print(f"[Weather Station] Publishing to {BROKER}/{TOPIC}")
    while True:
        data = read_sensors()
        client.publish(TOPIC, json.dumps(data))
        print(f"[Sent] {data}")
        time.sleep(60)

if __name__ == "__main__":
    main()
