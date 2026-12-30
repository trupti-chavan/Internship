from flask import Flask, request, jsonify
from database import execute_select, execute_query
server=Flask(__name__)

@server.get('/')
def home():
    return "<html><body><h1>Sensor Readings</html></body></h1>"

@server.route('/sensor/', methods=['GET', 'POST', 'PUT', 'DELETE'])
def sensor_data():
    if request.method=='POST':
        id=request.get_json().get('id')
        temperature=request.get_json().get('temperature')
        humidity=request.get_json().get('humidity')
        query=f"insert into sensor_data (id,temperature,humidity) values('{id}','{temperature}','{humidity}')"
        query=execute_query(query)
        extra_msg="Sensor Data added successfully..!"

    elif request.method=='PUT':
        id=request.get_json().get('id')
        temperature=request.get_json().get('temperature')
        humidity=request.get_json().get('humidity')
        query=f"update sensor_data set temperature={temperature},humidity={humidity} where id={id}"
        query=execute_query(query)
        extra_msg="Sensor Data updated successfully..!"

    elif request.method=='DELETE':
        id=request.get_json().get('id')
        query=f"delete from sensor_data where id={id}"
        query=execute_query(query)
        extra_msg="Sensor Data deleted successfully..!"

    elif request.method=='GET':
        thr=request.args.get('thr',type=float)
        if thr is not None:
            query=f"select * from sensor_data where temperature<{thr}"
        else:
            query="select * from sensor_data"
        data=execute_select(query)
        extra_msg=f"{data}"

    custom_response={
        "response code": 200,
        "response msg": "OK",
        "extra_msg": extra_msg
    }

    return jsonify(custom_response)

    

if __name__ == '__main__':
    server.run(host='0.0.0.0',port=7000, debug=True)