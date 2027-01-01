import paho.mqtt.client as mqtt
import mysql.connector
db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="abcd",
    database="smart_home"

)
cursor=db.cursor()
def on_connect(client,uerdata,flags,rc):
    print("mqtt connected !:",rc)
    client.subscribe("sensor/#")
def on_message(client,uersdata,msg):
    value =float(msg.payload.decode())  
    print("topic:",msg.topic)
    print("payload:",value )
    sql="insert into sensor_data(topic,value)values (%s,%s)" 
    data=(msg.topic,value)
    cursor.execute(sql,data)
    db.commit()
    print("inserted data successfully")
client=mqtt.Client()
client.on_connect=on_connect
client.on_message=on_message
client.connect("localhost",1883)
client.loop_forever()