# reshaping - it means changing the shape of an array, like adding and removing the elements. 

# reshaping from 1-D to 2-D
import numpy as np
a = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
a1 = a.reshape(4,3)
print(a1)

# reshaping from 1-D to 3-D
import numpy as np
b = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
b1 = b.reshape(2, 3, 2)
print(b1)

# return copy or view
import numpy as np
c = np.array([1,2,3,4,5,6,7,8])
print(c.reshape(2, 4).base)

# unknown dimension - you are only allowed to have one unknown dimension. pass -1.
import numpy as np
d = np.array([1,2,3,4,5,6,7,8])
d1 = d.reshape(2, 2, -1)
print(d1)

# flattening the array by converting multidimensional array in 1-D.
import numpy as np
e = np.array([[1,2,3], [4,5,6]])
e1 = e.reshape(-1)
print(e1)

# there are a lot of functions for changing the shape of an array in numpy. like flatten, ravel and also rearranging the element rot90, flip, fliplr, flipud.
# they all are actually comes under advanced numpy.
