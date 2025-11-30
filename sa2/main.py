# #1
# class Animal:
#     type="Mammal"
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# dog=Animal("Bobik","10")
# dog2=Animal("Bruno","5")
# print(dog.name)
# print(dog.age)
# print(dog2.name)
# print(dog2.age)
# dog.type="Mammalmas"
# print(dog.type)
# print(dog2.type)
# #2
# class Laptop:
#     def __init__(self,brand,model,ram,price):
#         self.brand=brand
#         self.model=model
#         self.ram=ram
#         self.price=price
#     def __str__(self):
#         return f"Laptopni brandi {self.brand}, modeli {self.model}, xotirasi {self.ram}, va narxi esa {self.price} turadi."
# laptop1=Laptop("HP","gaming","8","1700")
# laptop2=Laptop("HP","company","16","2000")
# print(laptop1)
# print(laptop2)
# #3
# class Student:
#     school="Najot Ta'lim"
#     def __init__(self,name,age,course):
#         self.name=name
#         self.age=age
#         self.course=course
#     def student_info(self):
#         return f"Ismi {self.name}, yoshi {self.age}, {self.course} o'qiydi {Student.school}"
# student1=Student("Saidansaf",10,"IT")
# print(student1.student_info())
# print("kurs ozgartirildi")
# student1.course="backend boshlandi"
# print(student1.student_info())
# #4
# class Phone:
#     generation = 5
#     def __init__(self, brand, model, color):   # to‘g‘ri init
#         self.brand = brand
#         self.model = model
#         self.color = color
#     def phone_info(self, owner):
#         return f"{owner}, brandi {self.brand}, modeli {self.model}, rangi {self.color}"
# phone1 = Phone("iPhone", 17, "black")
# print(phone1.phone_info("saidansaf"))