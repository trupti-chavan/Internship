from soil_moisture import soil_moisture
from database import execute_select,execute_query

v1=soil_moisture()    #obj of class
while True:
    print("1.Add data.")
    print("2.update data.")
    print("3.Select threshold level.")
    print("4.Delete selected data.")
    print("5.Display data.")
    print("6.Exit.")
    choice=int(input("Enter the choice: "))
    if choice==1:
        v1.add_data()
       
    elif choice==2:
        v1.update_data()
       
    elif choice==3:
        v1.threshold_val()
     
    elif choice==4:
        v1.delete_data()
     
    elif choice==5:
        query="select * from soil_moisture;"
        logs=execute_select(query)
        print("Sensor's data: ",logs)

    elif choice==6:
        print("Exit...")
        break
      
    else:
        print("Invalid choice...")

