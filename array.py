# Now we will create a numpy ndarray object
# the array object in numpy is call ndarray
#aray()

import numpy as np
x = np.array([1, 2, 3, 4, 5])
print(x)
print(type(x))

# we can also pass a list, tuple or any array like object with array(), and it will converted to ndarray.

import numpy as np
y = np.array((6, 7, 8, 9))
print(y)
print(type(y))


# Dimensions in Arrays - a dimensions in arrays is one level of array depth(nested array)


# 0-D Arrays - scalars are the elements in an array, each value in an array is a 0-D

# Now we will create 0_d array with value 42
import numpy as np
x=np.array(42)
print(x) 

#1-D Arrays - an array that has 0-D arrays as its element is called uni directional or 1-D Array
import numpy as np
y=np.array([1, 2, 3, 4, 5])
print(y) 

#Create a 2-D Array containing two arrays with certain values
import numpy as np
z=np.array([[9, 8, 7],[6, 5, 4]])
print(z)

# Now we will create a 3-D array with two 2-D array 
import numpy as np
a=np.array([[[4, 5, 6],[6, 5, 4]],[[1, 2, 3],[3, 2, 1]]]) 
print(a) 

#check how many dimensions the array have: ndim attribute
import numpy as np
p = np.array(42)
q = np.array([1, 2, 3, 4, 5])
r = np.array([[9, 8, 7],[6, 5, 4]])
s = np.array([[[4, 5, 6],[6, 5, 4]],[[1, 2, 3],[3, 2, 1]]])

print(p.ndim)
print(q.ndim)
print(r.ndim)
print(s.ndim)

#create an array with 5-Dimensions and verify that it has 5 dimensions
import numpy as np
b=np.array([1, 2, 3, 4, 5], ndmin=5)
print(b)
print('number of dimensions: ', b.ndim)