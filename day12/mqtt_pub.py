import paho.mqtt.client as mqtt

pub_cli=mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

pub_cli.connect(host='127.0.0.1')

pub_cli.loop_start()

payload = input("Enter temp to be published: ")
msg_info = pub_cli.publish(topic='sensor/temp',payload=payload, qos=1)
msg_info.wait_for_publish()
print("published msg: ", payload)

pub_cli.loop_stop()

pub_cli.disconnect()