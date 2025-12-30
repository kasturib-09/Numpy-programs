# Iterating array - it means going through the elements one by one or step by step. like for loop.

# Iterate the element of 1-D
import numpy as np 
a = np.array([1, 2, 3])
for i in a:
    print(i)

# Iterate 2-D
import numpy as np 
b = np.array([[1,2,3], [4,5,6]])
for i in b:
    print(i)

# Iterate on each scalar element of the 2-D
import numpy as np 
c = np.array([[1,2,3], [4,5,6]])
for i in c:
    for j in i:
        print(j)

# Iterate 3-D
import numpy as np 
d = np.array([[[1,2,3], [4,5,6], [7,8,9], [10,11,12]]])
for i in d:
    for j in i:
        for k in j:
            print(k)

# Iterating arrays using the nditer() function.
# Now we will iterate on each scalar element.
import numpy as np
e = np.array([[[1,2], [3,4], [5,6], [7,8]]])
for i in np.nditer(e):
    print(i)

# Now we will iterate with different step sizes.
import numpy as np
f = np.array([[1,2,3,4], [5,6,7,8]])
for i in np.nditer(f[:, ::2]):
    print(i)
    