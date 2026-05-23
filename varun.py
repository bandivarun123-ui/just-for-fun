
"""x = 16
y = 37
z = 98
print(x,y,z,end=" nn")
print(x,end="-@-")
print(y,end="-@-")
print(z)"""



"""a = "hello"
b = 23
print("name :"+a+",age:"+str(b))"""


"""A ="Hyderbad"
B ="Chennai"
X = 10000
Y = 5000
print("The city of  "+ A +" has "+ str(X)+" people")
print("The city of  "+ B +" has "+ str(Y)+" people")"""




"""name = "varun"
age = 23
print(f" my name is {name} and my age is {age} ")
studentname = "madhu"
age = 30
course = "python"
coursefee = 30000

print(f"student name : {studentname} ,age : {age} ,course : {course},course fee : {coursefee}",end = "done")
print(f"student name : {studentname} " ,f" age : {age }" ,f" course : {course} ",f" course fee : {coursefee} ",sep = "@",end = "done")"""


"""s = f"hello"
print(s)
a = 34.9282737
print(f"marks:{a:.2f}")
print(f"marks : {a:.0f}")
print(f"marks : {a:.4}")
print(f"marks : {a:.4f}")
print(round(a))
print(round(a,3))
print(f"marks are : {round(a,1)}")"""


"""name = "varun"
age = 23
cgpa = 8.83
print("student name is : %s" %name)
print("his age is : %d" %age)
print("and his final year cgpa is %f" %cgpa)"""

"""a = 13
if a%2 == 0 :
 print("even")
else:
 print("odd")"""

"""a= 72
b = 22
c =12

if a>b and a>c :
 print(a)
elif b>a and b>c :
 print(b)
else :
 print(c)"""


"""n = 60
if n>=91 and n<=100:
 print(smart)
elif n>=81 and n<=90:
 print(super)
elif n>=71 and n<=80:
 print(good)
elif n>=61 and n<=70:
 print(average)
else:
 print("ok ok")"""


 
"""for i in range (1,21):
    if i%2 == 0 :
        continue
    print(i)

for i in range (1,16):
    if i == 10:
        continue
    print(i)"""

for i in range(1,31):
    if i%3 != 0:
        continue
    print(i)


word = "hello good evening all"
for ch in word:
    if ch in "aeiou":
        continue
    print(ch)


name = "power star pawan kalyan"
for ch in name:
    if ch in "aeiou":
        continue
    print(ch)

"""total = 0
for i in range(1,31):
    if i % 2 == 0:
        continue
    total = total+i
print("total sum is " , total)"""


multiple = 1

for i in range(1,11):
    if i == 5:
        continue

    print(i)
    multiple = multiple * i

print("Multiples are", multiple)

count = 0

for i  in  range(1,21):
    if i%2 == 0:
        continue

    print(i)
    count=count+1
print("count of odd numbers :", count)



"""for i in range(1,51):
    if i%2 == 0:
        continue
    if i%3 == 0:
        continue

    print(i)

"""a = input("enter your first number:")
b = input("enter your second number:")
print("sum is :", (a+b))
name  = input("how to start your self :")
print("how to start yorself: ",name)"""


"""for i in range(1,5,2):
    pass

for i in range(1,10,1):
    if i == 2:
        continue
    print(i)
    print("hello")"""




"""start = int(input("enter start value:"))
end = int(input("enter end value:"))
count = 0

print("these are start and end values of an odd number ")

for i in range(start , end+1):
    if i % 2 != 0:
        print(i)
        count = count+1
    print(count)"""

"""start = int(input("enter your start  number:"))
end =  int(input("enter your end number :"))

for i in range(start,end+1):
    if i%3==0 :
        continue
    else:
        print(i)"""


"""start = int(input("enter number:"))
end = int(input("enter your number:"))
sum = 0
for i in range(start,end+1):
    if i%2 == 0:
        print(i)
        sum = sum + i

print("the total sum of even numbers are :", sum)"""



"""start = int(input("enter start value:"))
end = int(input("enter end value:"))
count = 0

print("these are start and end values of an odd number ")
for i in range(start , end+1):
    if i % 2 != 0:
        print(i)
        count = count+1
print(count)"""

"Count how many numbers are divisible by both 2 and 5 between 1 and 100"

"""start =  int(input("enter your start value:"))
end = int(input("enter your end value:"))
count = 0
for i in range(start,end+1):
    if i%2 == 0 and i%5 == 0:
        print(i)
        count = count+1

print(count)"""

"Print the multiplication table of a given number using a loop"

num =  int(input("enter your number:"))
for i in range(1,11):
    print(num , "*" , i ,"=", num*i)
    



"""

"""
"Count Total Digits"


num = 123465
count = 0

while num > 0:
    num = num//10
    print(num)
    count = count+1

print(count)"""



