class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        return (self.name,self.age)
    
    def adult(self):
        if self.age>18:
            return "big"
        return "small"
    
s1=Student("Keshav",19)
print(s1.display())
print(s1.adult())
