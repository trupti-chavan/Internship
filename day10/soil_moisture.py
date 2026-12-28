from database import execute_query,execute_select

class soil_moisture:
    def __init__(self,sensor_id=0,moisture_level=0.0):
        self.__sensor_id=sensor_id
        self.__moisture_level=moisture_level

    def accept_data(self):
        self.__sensor_id=int(input("Enter the sensor id: "))
        self.__moisture_level=float(input("Enter the moisture level: "))

    def display_data(self):
        print(f"Sensor id: {self.__sensor_id}")
        print(f"Moisture level: {self.__moisture_level}")
        #print(f"recorded at: {self.}")

    def add_data(self):
        self.accept_data()
        query=f"insert into soil_moisture(sensor_id,moisture_level) values ({self.__sensor_id},{self.__moisture_level});"
        execute_query(query)

    def update_data(self):
        self.__sensor_id=int(input("Enter the sensor id to update: "))
        self.__moisture_level=float(input("Enter the moisture level to update: "))
        query=f"update soil_moisture set moisture_level={self.__moisture_level} where sensor_id={self.__sensor_id}"
        execute_query(query)
        print("Data updated sucessfully")

    def threshold_val(self):
        self.moisture_level=float(input("Enter the moisture level: "))
        query=f"select * from soil_moisture where moisture_level<={self.moisture_level}"
        data=execute_select(query)
        for i in data:
            print(i)

    def delete_data(self):
        self.__sensor_id=int(input("Enter sensor id to delete: "))
        query=f"delete from soil_moisture where sensor_id={self.__sensor_id}"
        execute_query(query)
        print("Deleted successfully...")
        
        
        
