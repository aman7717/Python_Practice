#Arithmetic Operators
x=15
y=4
print(x+y)
print(x-y)
print(x*y)
print(x**y)
print(x/y)
print(x//y)
print(x%y)
#Comparison Operators
a=10
b=20
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)
print(a > b and a < b)
print(20 > a > 5 )
#Assignment Operators
x=5
print(x)
x+=3
print(x)
x-=2
print(x)
x*=2
print(x)
x**=3
print(x)
x/=2
print(x)
x//=3
print(x)
x%=3
print(x)
#Logical Operators
a=5
print(a>3 and a<10)
print(a>3 or a<4)
print(not(a>3 and a<10))
#Bitwise Operators
a=10
b=4
print(a&b)
print(a|b)
print(a^b)
print(~a)
print(a<<2)
print(a>>2)
#Membership Operators
x="Hello World"
print('H' in x)
print('hello' not in x)
#Identity Operators
x=5
y=5
print(x is y)
print(x is not y)
#Ternary Operator
a=10
b=20
print("a is greater than b") if a>b else print("b is greater than a)")
#Operator Precedence
x=10
y=20
z=30
print(x+y*z)
print((6 + 3) - (6 + 3))
print(100 + 5 * 3)