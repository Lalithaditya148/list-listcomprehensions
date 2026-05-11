Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
a={3,5.7,"python",8+9j,True,False}

a
{False, True, 'python', 3, 5.7, (8+9j)}
type(a)
<class 'set'>
b={8,9,3,0,1,2}
b
{0, 1, 2, 3, 8, 9}
type(b)
<class 'set'>
a={1,2,3,4,5,6,7}
a.add(10)
a
{1, 2, 3, 4, 5, 6, 7, 10}
#issubset()
a={1,2,3,4,5,6,7,8,9}
b={7,8,9}
b.issubset(a)
True
a.issubset(b)
False
#issuperset()
a={1,2,3,4,5,6,7,8,9}
b={7,8,9}
a.issuperset(b)
True
b.issuperset(a)
False
#union
a={1,2,3,4,5,6,7}
b={1,2,3,4,5,6,7,8,9}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}

#intersection()
a={2,3,4,5,6,7,8}
b={1,5,7,8,9,10}
a.intersection(b)
{8, 5, 7}
#update()
a={10,11,12,13,14,15}
b={13,14,15,16,17}
a
{10, 11, 12, 13, 14, 15}
a.update(b)
a
{10, 11, 12, 13, 14, 15, 16, 17}
b
{16, 17, 13, 14, 15}
b.update(a)
b
{10, 11, 12, 13, 14, 15, 16, 17}
b
{10, 11, 12, 13, 14, 15, 16, 17}
#difference()
a={1,2,3,4,5,6,7,8}
b={7,8,9,10,11,12}
a.difference(b)
{1, 2, 3, 4, 5, 6}
b.difference(a)
{9, 10, 11, 12}
#symmetric difference()
a={2,3,4,5,6,7,8}
b={1,5,6,7,8,9,10}
a.symmteric_difference
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    a.symmteric_difference
AttributeError: 'set' object has no attribute 'symmteric_difference'. Did you mean: 'symmetric_difference'?
a.symmteric_difference(b)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    a.symmteric_difference(b)
AttributeError: 'set' object has no attribute 'symmteric_difference'. Did you mean: 'symmetric_difference'?
a.symmetric_difference(b)
{1, 2, 3, 4, 9, 10}
b.symmetric_difference(a)
{1, 2, 3, 4, 9, 10}
#difference_update()
a={6,7,8,9,10}
b={1,3,5,6,7,8}
a.difference_update(b)
a
{9, 10}
a
{9, 10}
b.difference_update(a)
b
{1, 3, 5, 6, 7, 8}
#symmetric_difference_update()
a={1,2,3,4,5,6,7,8,9}
>>> b={6,7,8,10,11,12}
>>> a.symmetric_difference_update(b)
>>> a
{1, 2, 3, 4, 5, 9, 10, 11, 12}
>>> b.symmetric_difference_update(a)
>>> b
{1, 2, 3, 4, 5, 6, 7, 8, 9}
>>> #intersection_update()
>>> a={10,20,30,40,50,60}
>>> b={40,50,60,70,80,90}
>>> a.intersection_update(b)
>>> a
{40, 50, 60}
>>> b.intersection_update(a)
>>> b
{40, 50, 60}
>>> #pop()
>>> a={6,7,8,9,10,11,12}
>>> a.pop()
6
>>> a.pop(9)
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    a.pop(9)
TypeError: set.pop() takes no arguments (1 given)
>>> a.remove(11)
>>> a
{7, 8, 9, 10, 12}
>>> #discard
>>> a={5,6,7,8,9}
>>> a.discard(9)
>>> 
>>> a
{5, 6, 7, 8}
>>> a.index(2)
Traceback (most recent call last):
  File "<pyshell#85>", line 1, in <module>
    a.index(2)
AttributeError: 'set' object has no attribute 'index'
>>> a.count(8)
Traceback (most recent call last):
  File "<pyshell#86>", line 1, in <module>
    a.count(8)
AttributeError: 'set' object has no attribute 'count'
#isdisjoint{}
a={4,5,6,7,8,9}
b={1,2,3,4,5,6}
a.isdisjoint(b)
False
b.isdisjoint(a)
False
a={3,4,5,6}
b={7,8,9,10}
a.isdisjoint(b)
True
#clear()
a={5,6,7,8,9}
a.clear()
a
set()
b=set()
b.add(10)
b
{10}
a={6,7}
a.copy()
{6, 7}
a
{6, 7}
