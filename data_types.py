# data types in python: string, integer, float, boolean, complex
# data types in numpy: 
# i for integer
# b for boolean
# u for unsigned integer
# f for float
# c for complex float
# m for timedelta
# M for datetime 
# O for object
# S for string
# U for unicode string
# V - memory 

# checking the datatype of numpy array - dtype
import numpy as np
a = np.array([1, 2, 3, 4])
print(a.dtype)

# checking the datatype of numpy array - string
import numpy as np
b = np.array(['apple', 'banana', 'mango']) 
print(b.dtype)

# creating array with a defined data type:
import numpy as np
c = np.array([1, 2, 3, 4], dtype='S') 
print(c)
print(c.dtype)

# create an array with data type of 4 byte int:
import numpy as np
d = np.array([1, 2, 3, 4], dtype='i4')
print(d)
print(d.dtype)

 # if a type is given in which the elements cannot be casted then numpy will raise error. what if a value cannot be converted?
'''import numpy as np
e = np.array(['a', '2', '3'], dtype='i')
print(e.dtype) '''

# converting data type in existing array - astype() (bool to int conversion)
import numpy as np
f = np.array([1.1, 2.1, 3.2])
f1 = f.astype('i')
print(f1)
print(f1.dtype)




