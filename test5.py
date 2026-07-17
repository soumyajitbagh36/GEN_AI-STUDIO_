import time
class Student:
    # constructor
    def __init__(self, name):
        print("Inside constructor")
        self.name = name
    def show(self):
        print("Hello, my name", self.name)
    # destructor
    def __del__(self):
        print("Object destroyed")
        
import time
class Student:
    # constructor
    def __init__(self, name):
        print("Inside constructor")
        self.name = name
    def show(self):
        print("Hello, my name", self.name)
    # destructor
    def __del__(self):
        print("Object destroyed")