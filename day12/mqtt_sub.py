import paho.mqtt.client as mqtt
def on_message(client, userdata, message):
    print("received message: ", message.payload)

    if message.payload.decode('utf-8')=='bye':
        sub_cli.disconnect()

sub_cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
sub_cli.on_message = on_message
sub_cli.connect(host='127.0.0.1')
sub_cli.subscribe(topic='sensor/temp', qos=1)
sub_cli.loop_forever()
