# IoT Data Collection and Storage System

## Project Overview

This project implements an IoT data collection and storage system using MQTT and Python.

Sensor data is generated and published through MQTT. A Python receiver subscribes to the MQTT topic, processes incoming messages, and stores the data into multiple database systems:

- MongoDB (NoSQL database)
- PostgreSQL (Relational database)
- Neo4j (Graph database)

The project demonstrates the integration of IoT technologies with different database platforms for big data storage and analysis.

---

## Technologies Used

- Python
- MQTT (Mosquitto)
- Paho MQTT
- MongoDB
- PostgreSQL
- Neo4j

---

## System Architecture

Sensor Simulator (sensor.py)
        |
        v
 MQTT Broker (Mosquitto)
        |
        v
 Receiver (receiver.py)
        |
   ------------------
   |       |        |
   v       v        v
MongoDB PostgreSQL Neo4j

---

## Project Components

### sensor.py

Simulates an IoT sensor by generating random temperature and humidity values and publishing them to the MQTT topic.

### receiver.py

Receives MQTT messages and stores sensor data into:

- MongoDB
- PostgreSQL
- Neo4j

---

## Example Message

```json
{
  "temperature": 25,
  "humidity": 60
}
```

## Installation

Install required packages:

```bash
pip install -r requirements.txt
```

## Run the Project

Start the MQTT broker:

```bash
mosquitto
```

Run the receiver:

```bash
python receiver.py
```

Run the sensor simulator:

```bash
python sensor.py
```

## Results

The system successfully:

- Receives MQTT messages
- Processes sensor data
- Stores data in MongoDB
- Stores data in PostgreSQL
- Stores data in Neo4j

## Author

Alisher Kamza