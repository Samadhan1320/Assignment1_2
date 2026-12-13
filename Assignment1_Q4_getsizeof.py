#The getsizeof() function in Python is used to measure the size of an object in bytes.
#Helps to understand how much memory an object is consuming in Python.




import sys   # sys is a built-in module in Python that provides access to some variables used or maintained by the interpreter.

a = 10
b = 10.5
c = " Jay Ganesh..."
d = [1, 2, 3,]
print(sys.getsizeof(a))
print(sys.getsizeof(b))
print(sys.getsizeof(c))
print(sys.getsizeof(d))

from sys import getsizeof

y = [5, 6, 7, 8]
print(getsizeof(y))