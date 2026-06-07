import paho.mqtt.client as mqtt
import time
import random
import json

client = mqtt.Client()
client.connect("localhost", 1883)

while True:
    data = {
        "temperature": random.randint(18, 35),
        "humidity": random.randint(30, 80)
    }

    client.publish("sensor/room1", json.dumps(data))
    print("sent:", data)

    time.sleep(2)