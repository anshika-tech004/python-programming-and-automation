#arithmetic operator
a= 5
b= 2
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)  #remainder

#Relational operator
a= 50
b=20
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a<=b)
print(a>=b)

#Assignment operator
num=10
num +=10
print("num:", num)   #20

num=10
num -=10
print("num:", num)  #0

num=10
num *=5
print("num:", num)  #50

num=10
num /=5
print("num:", num)  #2.0

num=10
num %=5
print("num:", num)  #0

num=10
num **=5
print("num:", num)  #100000

#Logical operator
print(not True)
print(not False)

a=20
b=70
print("AND operator:", a==b and b>a)  #False

a=20
b=70
print("OR operator:", a==b or b>a)   #True

#input 2 numbers and print sum
first= int(input("enter first number:"))
second= int(input("enter second number:"))
print("sum of these numbers are:", first + second)

#input 2 numbers print true if one is greater than or equal to another. if not print false
a= int(input("enter first number:"))
b= int(input("enter second number:"))
print(a>=b)

