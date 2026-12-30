from flask import Flask,request
from database import execute_query,execute_select

server=Flask(__name__)

@server.get('/')
def homepage():
    return "<html><body><h1>Smart Home Monitoring System</h1></body></html>"
@server.post('/add')
def add():
    light=request.form.get('light')
    fan=request.form.get('fan')
    temp=request.form.get('temp')
    query=f"insert into sensor_data(light,fan,temp) values({light},{fan},{temp})"
    execute_query(query)
    return "Data added successfully..!"

@server.get('/get')
def get():
    query="select * from sensor_data"
    data=execute_select(query)
    return f"Sensor data: {data}"

@server.get('/status')
def status():
    query=f"select light,fan,temp from sensor_data order by id desc limit 1"
    data=execute_select(query)
    return f"""Current status: {data}"""

if __name__=='__main__':
    server.run(host='0.0.0.0',port=5000,debug=True)
