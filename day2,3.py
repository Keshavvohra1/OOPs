class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        return (self.name,self.age)
    
    def change_age(self, new_age):
        self.age = new_age
    
    def adult(self):
        if self.age>=18:
            return "Big"
        return "Small"
    
s1=Student("Keshav",19)
s2 = Student("Rahul", 16)

print(s1.display())
print(s1.adult())
print(s2.adult())
