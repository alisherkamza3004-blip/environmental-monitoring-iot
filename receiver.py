from neo4j import GraphDatabase
import paho.mqtt.client as mqtt
import json
from pymongo import MongoClient
import psycopg2
import atexit


# CONFIG

MONGO_DB = "iot_db"
POSTGRES_DB = "iot_db"
MQTT_BROKER = "localhost"
MQTT_PORT = 1883
MQTT_TOPIC = "sensor/room1"
NEO4J_URI = "bolt://localhost:7687"
NEO4J_AUTH = ("neo4j", "newpassword123")


# MONGO

mongo = MongoClient("localhost", 27017)
db = mongo[MONGO_DB]
collection = db["sensor_data"]

# NEO4J

neo4j_driver = GraphDatabase.driver(NEO4J_URI, auth=NEO4J_AUTH)

def save_to_neo4j(temp, hum):
    try:
        with neo4j_driver.session() as session:
            session.run(
                """
                CREATE (r:SensorReading {
                    temperature: $temp,
                    humidity: $hum,
                    timestamp: datetime()
                })
                """,
                temp=temp,
                hum=hum
            )
        print("saved to Neo4j")
    except Exception as e:
        print("Neo4j error:", e)

@atexit.register
def close_neo4j():
    neo4j_driver.close()


# POSTGRES

def save_to_postgres(temp, hum):
    conn = None
    cur = None
    try:
        conn = psycopg2.connect(
            dbname=POSTGRES_DB,
            user="alisherkamza",
            host="localhost",
            port=5432
        )
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO sensor_data (temperature, humidity) VALUES (%s, %s)",
            (temp, hum)
        )
        conn.commit()
        print("saved to PostgreSQL")
    except Exception as e:
        print("PostgreSQL error:", e)
        if conn:
            conn.rollback()
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()


# MQTT HANDLER

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        temp = data.get("temperature")
        hum = data.get("humidity")
        print("received:", data)

        collection.insert_one(data)
        print("saved to MongoDB")

        save_to_postgres(temp, hum)
        save_to_neo4j(temp, hum)

    except Exception as e:
        print("Message processing error:", e)


# MQTT SETUP

client = mqtt.Client()
client.on_message = on_message
client.connect(MQTT_BROKER, MQTT_PORT)
client.subscribe(MQTT_TOPIC)
print("MQTT receiver started ✔")
client.loop_forever()