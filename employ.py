class Employee:
    def __init__(self):
        print("Employee Creating is succesful!")
    def __del__(self):
        print("Destructor is called")

def creating_Obj():
    print("Creating Object in progress...")
    emp = Employee()
    print("Function ending in progress...")
    return emp

print("Calling creating_Obj function...")
emp = creating_Obj()
print("Program ended")