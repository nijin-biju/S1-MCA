
class Time:
    def __init__(self, hour, minute, second):
        self.__hour = hour
        self.__minute = minute
        self.__second = second
    def __add__(self, other):
        total_seconds = self.__second + other.__second
        total_minutes = self.__minute + other.__minute + total_seconds // 60
        total_hours = self.__hour + other.__hour + total_minutes // 60
        return Time(total_hours, total_minutes % 60, total_seconds % 60)
    def display(self):
        print(f"{self.__hour:02d}:{self.__minute:02d}:{self.__second:02d}")
print("Enter first time:")
h1 = int(input("Enter hour: "))
m1 = int(input("Enter minute: "))
s1 = int(input("Enter second: "))
print("\nEnter second time:")
h2 = int(input("Enter hour: "))
m2 = int(input("Enter minute: "))
s2 = int(input("Enter second: "))
t1 = Time(h1, m1, s1)
t2 = Time(h2, m2, s2)
t3 = t1 + t2
print("\nFirst Time:")
t1.display()
print("Second Time:")
t2.display()
print("Sum of Two Times:")
t3.display()
