#9. Tuple Unpacking
#- Create a tuple containing a person's name, age, and city.
#- Unpack the tuple into three variables.
#- Display each variable

def tuple_unpacking():
    person="Trupti",19,"Sangli"
    print(f"Tuple packing: {person}")
    print('-'*80)

    name=person[0]
    age=person[1]
    city=person[2]

    print("Tuple Unpacking: ")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city}")
tuple_unpacking()