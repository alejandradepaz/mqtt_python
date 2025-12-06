import paho.mqtt.client as mqtt
import json

# leer configuración
with open("config.json") as file:
    config = json.load(file)

broker = config["broker"]
port = config["port"]
topic = config["topic"]

def on_message(client, userdata, msg):
    mensaje = msg.payload.decode()
    print(f"📩 Mensaje recibido en {msg.topic}: {mensaje}")

client = mqtt.Client()
client.connect(broker, port)

client.subscribe(topic)
client.on_message = on_message

print(f"Escuchando en el tópico: {topic} ...")

client.loop_forever()
