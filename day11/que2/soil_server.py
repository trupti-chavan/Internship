from flask import Flask,request
from database import execute_query,execute_select
server=Flask(__name__)

@server.get('/')
def homepage():
    return "<html><body><h1>Samrt Agriculture IoT Application</h1></body></html>"

@server.post('/add')
def add():
    sensor_id=request.form.get('sensor_id')
    moisture_level=request.form.get('moisture_level')
    query=f"insert into soil_moisture(sensor_id, moisture_level) values ('{sensor_id}','{moisture_level}')"    
    execute_query(query)
    return f"Data added with id {sensor_id} successfully..!"

@server.get('/get')
def get():
    query = f"select * from soil_moisture"
    data=execute_select(query)
    return f"Sensor data: {data}"

@server.put('/update')
def update():
    sensor_id=request.form.get('sensor_id')
    moisture_level=request.form.get('moisture_level')
    query=f"update soil_moisture set moisture_level={moisture_level} where sensor_id={sensor_id};"
    execute_query(query)
    return "Data updated successfully..!"

@server.delete('/delete')
def delete():
    sensor_id=request.form.get('sensor_id')
    query=f"delete from soil_moisture where sensor_id={sensor_id}"
    execute_query(query)
    return f"data od id {sensor_id} deleted successfully..!"

@server.get('/select')
def threshold():
    threshold=request.form.get('threshold')
    query=f"select * from soil_moisture where moisture_level<={threshold}"
    data=execute_select(query)
    return f"Sensor data below threshold: {data}"

if __name__ == '__main__':
    server.run(host='0.0.0.0',port=5000, debug=True)