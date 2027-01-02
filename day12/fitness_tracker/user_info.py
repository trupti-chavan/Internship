from flask import Flask, request, jsonify
from database import execute_query, execute_select_query
import paho.mqtt.publish as publish

server = Flask(__name__)

@server.route('/')
def home():
    return "Welcome to the Fitness Tracker API"

def send_mqtt(method, status):
    message = method + " : " + status
    publish.single("health/status", message, hostname="localhost")

@server.route('/add', methods=['POST'])
def add():
    data = request.get_json()

    name = data.get('name')
    age = data.get('age')
    city = data.get('city')
    steps = data.get('steps')
    pulse = data.get('pulse')
    spo2 = data.get('spo2')
    body_temp = data.get('body_temp')

    query = f"INSERT INTO user_info (name, age, city, steps, pulse, spo2, body_temp) VALUES ('{name}', {age}, '{city}', {steps}, {pulse}, {spo2}, {body_temp})"

    execute_query(query)

    send_mqtt("ADD", "SUCCESS")
    return jsonify({"message": "User added successfully"})

@server.route('/all', methods=['GET'])
def all():
    query = "SELECT * FROM user_info"
    data = execute_select_query(query)
    send_mqtt("ALL", "SUCCESS")
    return jsonify(data)

@server.route('/info', methods=['GET'])
def info():
    id = request.args.get('id')
    if id is None:
        return jsonify({"error": "Missing 'id' parameter"})
    query = f"SELECT * FROM user_info WHERE id='{id}'"
    data = execute_select_query(query)

    send_mqtt("INFO", "SUCCESS")
    return jsonify(data)

@server.route('/update', methods=['PUT'])
def update():
    data = request.get_json()
    id = int(data.get('id'))
    city = data.get('city')
    query = f"UPDATE user_info SET city='{city}' WHERE id={id}"
    execute_query(query)
    send_mqtt("UPDATE", "SUCCESS")
    return jsonify({"message": "City updated successfully"})

@server.route('/steps', methods=['GET'])
def steps():
    query = "SELECT * FROM user_info ORDER BY steps DESC LIMIT 1"
    data = execute_select_query(query)
    send_mqtt("STEPS", "SUCCESS")
    return jsonify(data)

if __name__ == '__main__':
    server.run(host='0.0.0.0', port=4000, debug=True)