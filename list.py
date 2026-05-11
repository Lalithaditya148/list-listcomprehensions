Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

#list[]
a=[2,2.5,"python",6+8j,True,False]
a
[2, 2.5, 'python', (6+8j), True, False]
type(a)
<class 'list'>
b=8.9
type(a)
<class 'list'>
c=[8.9]
type(c)
<class 'list'>
#append
a=["python","java","c"]
a
['python', 'java', 'c']
a=("dsa","ai")
a
('dsa', 'ai')
a=["python",ml,"c"]
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a=["python",ml,"c"]
NameError: name 'ml' is not defined
a=["python","java","c"]
a
['python', 'java', 'c']
a.append("ml")
a
['python', 'java', 'c', 'ml']
a.append("dsa","ai")
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a.append("dsa","ai")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["dsa","ai"])
a
['python', 'java', 'c', 'ml', ['dsa', 'ai']]
#extend[]
a=["apple","banana","grapes"]

a
['apple', 'banana', 'grapes']
a.extend(1,"mango")
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a.extend(1,"mango")
TypeError: list.extend() takes exactly one argument (2 given)
a.extend(["mango","guva"])
a
['apple', 'banana', 'grapes', 'mango', 'guva']
#insert[]
a=["python","java","c","c++"]
a
['python', 'java', 'c', 'c++']
a.insert(1,"sql")
a
['python', 'sql', 'java', 'c', 'c++']
#index[]
a=["black","white","red","pink"]
a.index("red")
2
#copy()
a.copy()
['black', 'white', 'red', 'pink']
c
[8.9]
c=a.copy()
c
['black', 'white', 'red', 'pink']
#clear[]
a.clear()
a
[]
a.append("lalith")
a
['lalith']
a
['lalith']
#sort()
a=["c","ml","ai","ds","python"]
a.sort()
a
['ai', 'c', 'ds', 'ml', 'python']
b=[8,13,5,0,1,3,2]
b.sort()
b
[0, 1, 2, 3, 5, 8, 13]
#reverse()
a=["python","java","c","ml"]
a.revrse()
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    a.revrse()
AttributeError: 'list' object has no attribute 'revrse'. Did you mean: 'reverse'?
a.reverse()
a
['ml', 'c', 'java', 'python']
b=[0,9,8,7,6,5,4,3,2,1]
b.reverse()
b
[1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
>>> #pop()
>>> a=["hi","hello","how"]
>>> a.pop()
'how'
>>> a
['hi', 'hello']
>>> a.pop("hello")
Traceback (most recent call last):
  File "<pyshell#67>", line 1, in <module>
    a.pop("hello")
TypeError: 'str' object cannot be interpreted as an integer
>>> a.pop(1)
'hello'
>>> a
['hi']
>>> #remove()
>>> a=["hello","hi"]
>>> a.remove()
Traceback (most recent call last):
  File "<pyshell#72>", line 1, in <module>
    a.remove()
TypeError: list.remove() takes exactly one argument (0 given)
>>> a.remove("hello")
>>> a
['hi']
>>> a="python"
>>> len(a)
6
>>> b=["python"]
>>> b
['python']
\
>>> len(b)
1
>>> #count()
>>> b=["c","c++","java","c"]
>>> b.count("c")
2
>>> b.count("java")
1
