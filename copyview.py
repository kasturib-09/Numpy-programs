# difference between numpy array copy and view
# we will make a copy, change in original array , and display both.

import numpy as np
a = np.array([1,2,3,4,5])
a1 = a.copy()
a[0] = 12
print(a)
print(a1)

# now we will make a view, change original, display both
import numpy as np
b = np.array([1,2,3,4,5])
b1 = b.view()
b[0] = 42
print(b)
print(b1)
