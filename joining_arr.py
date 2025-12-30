# joining the numpy array - here for this we will pass concatenate()

import numpy as np 
a1= np.array([1,2,3])
a2 = np.array([4,5,6])
a = np.concatenate((a1, a2))
print(a)

# joining of 2-D arrays along with rows(axis = 1) 
import numpy as np
b1 = np.array([[1,2], [3,4]])
b2 = np.array([[5,6], [7,8]])
b = np.concatenate((b1, b2), axis=1)
print(b)

# joining the array using the stack function:
import numpy as np 
c1= np.array([1,2,3])
c2 = np.array([4,5,6])
c = np.stack((c1, c2), axis=1)
print(c)

# stacking along with rows: hstack()
import numpy as np 
d1= np.array([1,2,3])
d2 = np.array([4,5,6])
d = np.hstack((d1, d2))
print(d)

# stacking along with column 
import numpy as np 
e1= np.array([1,2,3])
e2 = np.array([4,5,6])
e = np.vstack((e1, e2))
print(e) 

# stacking along with height(depth)
import numpy as np 
f1= np.array([1,2,3])
f2 = np.array([4,5,6])
f = np.dstack((f1, f2))
print(f)


