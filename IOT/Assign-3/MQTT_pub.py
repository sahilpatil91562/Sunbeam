import paho.mqtt.client as mqtt
import time
import random

# MQTT Broker
broker = "localhost"
port = 1883

# Create MQTT client
client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2,
    client_id="SmartHomePublisher"
)

# Connect to broker
client.connect(broker, port, 60)

client.loop_start()

try:
    while True:

        # Generate sensor readings (simulation)
        intensity = random.randint(0, 1023)
        temperature = round(random.uniform(20, 40), 2)

        # Publish LDR intensity
        client.publish("sensor/ldr", intensity)

        # Publish LM35 temperature
        client.publish("sensor/lm35", temperature)

        print("LDR Intensity:", intensity)
        print("Temperature:", temperature)

        time.sleep(5)

except KeyboardInterrupt:
    print("Publisher stopped")

finally:
    client.loop_stop()
    client.disconnect()