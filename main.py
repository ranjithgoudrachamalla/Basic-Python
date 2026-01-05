###variables
a=5
b=6
print("Sum:", a + b)
print("Difference:", b - a)
print("Product:", a * b)
print("Quotient:", b / a)
####Data Types
x=10
y="Hello"
z=3.14
d= True
e= [1, 2, 3]
f= (4, 5, 6)
g= { "name": "Alice", "age": 25 }
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(x))
print(type(y))

##Functions
def myfunction():
    print("hello world")
myfunction()

def add_num(num1, num2):
    print("Sum:", num1 + num2)
add_num(3, 4)

## for loop
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x)
for x in fruits:
  if x == "banana":
    break
  print(x)
for x in fruits:
  if x == "banana":
    continue
  print(x)
## while loop
i = 1
while i < 6:
  print(i)
  i += 1
## if else
a=20
b=15
if b > a:
    print("b is greater than a")
else:
    print("b is less than a")
if a > b:
    print("a is greater than b")
else:
    print("a is less than b")
