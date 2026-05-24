'''def greetings(name):
    print("welcome",name)'''

'''a=10
b=20
print("the sum is",a+b)'''

'''a=int(input("a value"))
b=int(input("b value"))
print(a+b)'''

'''details={"idnos":[10,20,30],
         "names":["ganesh","suresh","mahesh"],
         "marks":[60,70,80]}'''

'''if __name__=="__main__":
    a=[10,20,30,40,50]
    #a.append("code")
    a.extend("code")
    print(a)'''


'''def dummy( ):
    if __name__=="__main__":
        print("the program is run as script")
    else:
        print("this program is run as module")
dummy( )'''


#random module
'''import random
a=random.sample(range(10,40),10)
print(a)'''

#randint( )
'''import random
a=random.randint(30,50)
print(a)'''

#choice
'''import random
a=[10,20,30,40,50]
b=random.choice(a)
print(b)'''

#Dice code
'''import random
while True:
    input("enter the roll of dice")
    a=random.randint(1,6)
    print(a)
    option=input("roll again?(y/n)")
    if option=="y":
        continue
    elif option=="n":
        break
    else:
        print("invald option")'''

#calender
'''import calendar
year=2026
month=5
print(calendar.month(year,month))'''

'''import calendar
year=2026
print(calendar.calendar(year))'''

'''import calendar
year=int(input("enter the year"))
month=int(input("enter the month"))
print(calendar.month(year,month))'''

#date&time
'''from datetime import date
a=date.today( )
print(a)'''

'''import datetime
a=datetime.datetime.now( )
print(a)'''

#epoch time
'''import time
a=time.time( )
print(a)

b=time.localtime(a)
print(b)

print(f"today date is {b.tm_mday} - {b.tm_mon} - {b.tm_year}")

print(f"today time is {b.tm_hour} - {b.tm_min} - {b.tm_sec}")

print(f"day is {b.tm_wday} - {b.tm_yday} - {b.tm_isdst}")'''


'''import random
import time
for i in range(10):
    a=random.randint(1,10)
    print(a)
    time.sleep(2)'''


#regular expressions(regex)
'''a="codegnan is in vjd"
print(a)'''

'''a="codegnan\nis\tin\nvjd"
print(a)'''

#rstring
'''a=r"codegnan\nis\tin\nvjd"
print(a)'''

#compile(),search(),findall(),split(),sub()
#sequence characters
'''\w->it matches alphanumeric
\W->it matches non-alpha-numeric
\d->it matches any digit
\D->it matches-non-digit
\s->it represents white spaces
\S->it reprsents non-white spaces'''


#compile( )
import re
a="map maths cat cash money cup cap mug codegnan"
'''b=re.compile(r"m\w\w\w")
print(b)

#search()
c=b.search(a)
print(c)'''

'''c=re.search(r"m\w+",a)
print(c)'''


#findall( )
'''b=re.findall(r"m\w+",a)
print(b)'''

'''c=re.findall(r"c\w+",a)
print(b)'''


#split( )
'''a=re.split(r"m",a)
print(a)'''


'''b=re.split(r"\S",a)
print(b)'''


#sub
'''a=re.sub(r"maths","Science",a)
print(a)'''


#\d
import re
'''a="year 2026 month 5 date 22"
b=re.findall(r"\d+",a)
print(b)'''


#synax error
'''for i in range(10)
print(i)'''

#run_time error
'''a=int(input("a value"))
b=int(input("b value"))
print(a//b)'''#10//0-> zero division error


#logical error
'''a=4
b=9
if a<b:
    print("true")'''#correct


'''a=10
b=20
if a>b:
    print("greater")'''


#exception handling
'''while True:
    a=int(input("a value"))
    b=int(input("b value"))
    try:
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("optional")
    finally:
        print("program ends")'''










































