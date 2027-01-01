import paho.mqtt.client as mqtt
import time

client = mqtt.Client()
client.connect("localhost",1883)
while True:
    intensity=input("Enter intensity to be published: ")
    temp=input("Enter temperature to be published: ")
    client.publish("sensor/idr",intensity)
    client.publish("sensor/lm35",temp)
    print("LDR",intensity)
    print("temperatur ", temp)
    time .sleep(5)