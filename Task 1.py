Information = {"Jhon": 78, "Alice":92, "Smith": 56}
for key,value in Information.items():
    print(key,":",value)

name= input("Enter a student's Name: ")
if name in Information.keys():
    print(f"{name}'s marks: {Information[name]}")
else:
    print("Student not found.")
