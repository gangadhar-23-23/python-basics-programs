Python 3.10.2 (tags/v3.10.2:a58ebcc, Jan 17 2022, 14:12:15) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
print(int)
<class 'int'>
a=20
type(a)
<class 'int'>
b=-5
type(b)
<class 'int'>
num=0
type(num)
<class 'int'>
print("float")
float
c=8.5
type(c)
<class 'float'>
d=-89.98
type(d)
<class 'float'>
e=0.0

type(e)
<class 'float'>
print("boolean")
boolean
a=True
type(a)
<class 'bool'>
b=False
type(b)
<class 'bool'>
True+True
2
True+False
1
false*True
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    false*True
NameError: name 'false' is not defined. Did you mean: 'False'?
False*True
0
False-True
-1
a=8+7j
type(a)
<class 'complex'>
b=89j
type(b)
<class 'complex'>
c=5
type(c)
<class 'int'>
a.real
8.0
a.imag
7.0
print("string")
string
s="hello world"
len(s)
11
s[7]
'o'
s[18]
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    s[18]
IndexError: string index out of range
s[-20]
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    s[-20]
IndexError: string index out of range
type(s)
<class 'str'>
s="acf4%3234pl"
len(s)
11
s[0]
'a'
type(s[1])
<class 'str'>
type(s[3])
<class 'str'>
s[-2]
'p'
s[1]="h"
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    s[1]="h"
TypeError: 'str' object does not support item assignment
int()
0
float()
0.0
complex()
0j
str()
''
print("list")
list
l=[56,78,98,87,56,76,"apple","banana",9.7]
type(l)
<class 'list'>
l[6]
'apple'
l[1]=99
print(l)
[56, 99, 98, 87, 56, 76, 'apple', 'banana', 9.7]
l[6][2]
'p'
l[6][2]='h'
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    l[6][2]='h'
TypeError: 'str' object does not support item assignment
l[5]=6+9j
print(l)
[56, 99, 98, 87, 56, (6+9j), 'apple', 'banana', 9.7]
l[5]
(6+9j)
l[5][1]
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    l[5][1]
TypeError: 'complex' object is not subscriptable
