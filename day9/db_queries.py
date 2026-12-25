import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="abcd",
    database="iot_db"
)

id=int(input("Enter id: "))
temperature=float(input("Enter temperature: "))
humidity=float(input("Enter Humidity: "))
gas_value=int(input("Enter the gas value: "))

query= f"insert into sensor_data (id,temperature,humidity,gas_value) values (%s,%s,%s,%s)"

c1=connection.cursor()
c1.execute(query,(id,temperature,humidity,gas_value))
connection.commit()
print("Data written...")
c1.close()
connection.close()