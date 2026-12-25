import mysql.connector

connection=mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="abcd",
    database="iot_db"
)
v_id=int(input("Enter id: "))
v_temp=float(input("Enter temperature: "))
query=f"update sensor_data set temperature ={v_temp} where id={v_id};"
c1=connection.cursor()
c1.execute(query)
connection.commit()
print("Data updated...")
c1.close()
connection.close()
