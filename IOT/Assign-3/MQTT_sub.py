import paho.mqtt.client as mqtt
import mysql.connector

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sahil@123",
    database="smarthome"
)

cursor = db.cursor()

# Function to receive MQTT messages
def on_message(client, userdata, msg):

    topic = msg.topic
    value = float(msg.payload.decode())

    if topic == "sensor/ldr":
        sensor = "LDR"

    elif topic == "sensor/lm35":
        sensor = "LM35"

    else:
        return

    # Insert data into database
    sql = """
    INSERT INTO sensor_data
    (name, topic, sensor_value)
    VALUES (%s, %s, %s)
    """

    data = (sensor, topic, value)

    cursor.execute(sql, data)
    db.commit()

    print(sensor, ":", value)
    print("Data inserted into database")


# Create MQTT client
client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="SmartHomeSubscriber"
)

# Subscribe function
client.on_message = on_message

# Connect to MQTT broker
client.connect("localhost", 1883, 60)

# Subscribe to topics
client.subscribe("sensor/ldr")
client.subscribe("sensor/lm35")

print("Waiting for sensor data...")

# Receive messages continuously
client.loop_forever()