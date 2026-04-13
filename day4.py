class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name, self.age)

    def is_adult(self):
        return self.age >= 18

    def change_age(self, new_age):
        self.age = new_age
    
    def greet(self):
        print("Hello",self.name)