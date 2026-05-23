def greet():
    print("hello varun")
greet()

def fun(a,b):
    print(a,b)
fun(10,20)

def fun1(a=10,b=20):
    print(a+b)
    print(a-b)
fun1(40,30)
fun1(20)

def fun2(b=12,a=0):
    print("varun age is ," ,(a,b))
fun2(23)

def fun3(*a,**b):
    print(a)
    print(b)
    print(a,b,sep= "\n")
fun3(1,6,8,9)
fun3(10,e = 70,d = 50)


def find_even(n):
    for i in range(1,n+1):
        if i%2 == 0:
            print(i)

find_even(50)

def find_odd(n):
    for i in range(1,n+1):
        if i%2 == 1:
            print(i)
find_odd(50)





def two_table(n):
    for i in range(1,n+1):
        print(12*i)
two_table(10)


def multiples(n):

    for i in range(1,n+1):
        product=1
        product*=i
        print(product)
multiples(10)

def fun4 (*a):
    print(sum(a))
fun4(1,2,3,4,5)




def largest(a=24, b=26):
    if a > b:
        print(a)
    else:
        print(b)

largest()



def large(*a):
    print(max(a))

large(10,20,990,40,50)


def small(*b):
    print(min(b))

small(5,868,1,59,9)



def find_even_odd(*a):
    for i in a:
        if i%2 == 0:
            print("even:" ,i)
        else:
            print("odd :", i)

find_even_odd(10,84,394,494,3,383,3494)



def remove_vowels(alphabets):
    for i in alphabets:
        if i.lower() in "aeiou":
            continue
        print(i, end="")

remove_vowels("hello VARUN how are YOU")


x = lambda a,b :a+b
print(x(10,20))





