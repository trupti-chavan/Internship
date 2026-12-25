import mysql.connector

connection=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="abcd",
    database="iot_db"
)

query=f"select * from sensor_data"

c1=connection.cursor()
c1.execute(query)
sensor_data=c1.fetchall()

print("Sensor data: ")
for row in sensor_data:
    print(row)
c1.close()
connection.close()