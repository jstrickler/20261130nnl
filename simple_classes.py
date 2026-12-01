from datetime import date

bd = date(2014, 8, 1)
print(bd)
print(f"{bd.year = }")
print(f"{bd.strftime("%Y") = }")
print()
name = "Guido von Rossum"   #  name = str("Guido von Rossum")
x = 5   # x = int(5)

class Dog:
    def bark(self):
        print("woof! woof!")

d1 = Dog()
d2 = Dog()
d1.bark()
d2.bark()


