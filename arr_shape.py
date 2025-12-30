# shape of an array - the shape of an array is the number of elements in each dimensions.
# now we will try to get the shape of any array.
import numpy as np
a = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print(a.shape)
# (2,4) it means array has 2 dimensions and 4 elements.

# create 5-D array using ndmin :
import numpy as np
b = np.array([1,2,3,4], ndmin=5)
print(b)
print('shape of an array is ', b.shape)
