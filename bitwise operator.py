Python 3.12.10 (tags/v3.12.10:0cc8128, Apr  8 2025, 12:21:36) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a=10
>>> b=5
>>> print(a&b)
0
>>> a=20
>>> b=10
>>> print(a&b)
0
>>> a=15
>>> b=12
>>> print(a&b)
12
>>> 
>>> a=23
>>> b=17
>>> print(a&b)
17
>>> a=23
>>> b=15
>>> print(a&b)
7
>>> a=23
>>> b=15
>>> print(a and b)
15
>>> a=18
>>> b=12
>>> print(a&b)
0
>>> a=13
>>> b=15
>>> print(a|b)
15
>>> a=23
>>> b=15
>>> print(a|b)
31
a=23
b=15
print(a^b)
24
a=10
print(~a)
-11
a=-10
print(~a)
9
a=15
print(a<<2)
60
a=15
print(a>>2)
3
a=input("Enter the number:")
Enter the number:27
print(a)
27
a=20
b=10
print(a+b)
30
a=input("Enter the number").split(',')
Enter the number10,20,30,40,50
print(a)
['10', '20', '30', '40', '50']
a=list(map(int,input("enter the number").split()))
enter the number10 20 30 40
print(a)
[10, 20, 30, 40]
a=tuple(map(int,input("enter the number:").split()))
enter the number:10 20 30 40
print(a)
(10, 20, 30, 40)
a=set(map(int,input("enter the number:").split()))
enter the number:10 20 30 40
print(a)
{40, 10, 20, 30}
a=set(map(float,input("enter the number:").split()))
enter the number:10 20 30 40
print(a)
{40.0, 10.0, 20.0, 30.0}
username,password=input("enter the username and password")
enter the username and passwordharsha
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    username,password=input("enter the username and password")
ValueError: too many values to unpack (expected 2)
username=input("enter the username")
enter the usernameharsha
password==input("enter the password")
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    password==input("enter the password")
NameError: name 'password' is not defined
password=input("enter the password")
enter the passwordharsha
print(username and password)
harsha
print("username:",username)
username: harsha
print("password:",password)
password: harsha
