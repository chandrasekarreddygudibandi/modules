#modules
#a module in python is a single python file with consist python code
#it typicllay consist of functions, class, attrubuies,and variables that can be use in other python scripts or program
#example of modules math.py,random.py,mymodule.py
#package
#a package in python is a dictory containing one or more python modules and __init__.py file
#the __init__.py can be empty or contain instilazion code for the package
#num py ,pandas,djngo
#libary
#libary is a consist of mutiple modules and packages
#examples reqestes,numpy,pandas,matplotlip
#note
#every python file is a module and import and every python file saved as with variable name as __main__
'''def greetings(name):
    print("Welcome",name)


a=int(input())
b=int(input())
print("The sum is",a+b)


details={"idnos":[10,20,30],
         "names":["harshith","gopi","krishana"]
         "marks":[70,80,90]}


if __name__=="__main__":
    a=[10,20,30,40,50]
    a.append("code")
    a.extend("code")
    print(a)


def dummy():
    if __name__=="__main__":
        print("this program is run as script")
    else:
        print("this program is run as module")
dummy()


#math module
import math
print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(math.pow(2,2))
print(math.log(10))
print(math.sin(30))
print(math.cos(60))
print(math.tan(45))
print(math.ceil(0.4))
print(math.ceil(4.9))
print(math.floor(6.9))
print(math.factorial(120))


from math import pi,sqrt,log
print(pi)
print(sqrt(2))
print(log(20))


#sys module
import sys
print(sys.path)

for i in sys.path:
    print(i)

print(sys.version)


#os module
import os
print(os.path)
print(os.getcwd())
print(os.listdir())
print(os.mkdir("june25"))
print(os.chdir("C:\\Users\\chand\\Desktop"))
print(os.listdir())


#ramdom modules
#to generate a random number in python
import random
a=random.sample(range(10,40),5)
print(a)


#randint()
import random
a=random.randint(20,50)
print(a)


#choice()
import random
a=[10,20,30,40,50]
b=random.choice(a)
print(a)


#dice code
import random
while true:
    input("Enter the roll of dice")
    a.random.randint(1,6)
    print(a)
    option=input("Roll again? (y/n)")
    if option=="y":
        continue
    elif option=="n":
        break
    else:
        print("invalid option")


#calendar module
import calendar
year=2026
month=6
print(calendar.month(year,month))


import calendar
year=2026
print(calendar.calendar(year))


import calendar
year=int(input())
month=int(input())
print(calendar.month(year,month))


#date and time
from datetime import date
a=date.today()
print(a)


import datetime
a=datetime.datetime.now()
print(a)
 

import time
a=time.time()
print(a)#epoich time


b=time.localtime(a)
print(b)

print(f"Today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"Today time is {b.tm_hour}:{b.tm_min}:{b.tm_sec}")
print(f"Present day is {b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")


import random
import time
for i in range(10):
    a=random.randint(0,9)
    time.sleep(2)
    print(a)'''


#error handling
#1.syntax error->compile error
#2.runtime error->during execution time
#3.logical error->error in logic(it cant visible)
#syntax error
for i in range(10)
print(i)

#runtime error
a=int(input())
b=int(input())
print(a//b)


#logical error
a=10
if a>5:
    print("true")


