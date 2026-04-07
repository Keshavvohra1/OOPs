class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        return (self.age,self.name)
    
s1=Student("Keshav",19)
print(s1.display())
