import paho.mqtt.client as mqtt
import json

# leer configuración
with open("config.json") as file:
    config = json.load(file)

broker = config["broker"]
port = config["port"]
topic = config["topic"]

client = mqtt.Client()

# conectar al broker
client.connect(broker, port)

mensaje = input("Escribe el mensaje para enviar: ")

# publicar mensaje
client.publish(topic, mensaje)

print(f"✅ Mensaje enviado a {topic}: {mensaje}")

client.disconnect()
