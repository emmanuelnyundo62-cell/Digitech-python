my_dict = {"name":"nyundo","age":20,"tribe":"giriama"}
print(my_dict)

my_dict.clear()
print(my_dict)

backup = {"name" ,"age","city"}
print(backup)

backup = my_dict.copy()
print(backup)

key =("name","age","tribe")
value =("unknown")
default = dict.fromkeys(key,value)
print(default)

getting = backup.get("age")
print(getting)

key1 =backup.keys()
print(key1)

value1 = my_dict.values()
print(value1)

all_items = backup.items()
print(all_items)


popping = backup.pop("name")
print(popping)
print(backup)

popitem = backup.popitem()
print(popitem)


    
