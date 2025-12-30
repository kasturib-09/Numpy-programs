# Slicing array - slicing in python taking elements from one given index to another index.
# [start:end], [start:end:step]

# Now we will slice an element from 1 to 5:
import numpy as np
a=np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print(a[1:5])

# now we will slice from index 4 to the end value
import numpy as np
b=np.array([1, 2, 3, 4, 5, 6, 7, 8, 9]) 
print(b[4:]) 

# Now we will slice the element from the begining to index 4
import numpy as np
b=np.array([1, 2, 3, 4, 5, 6, 7, 8, 9]) 
print(b[:4]) 

# Negative slicing - index 3 to end
import numpy as np
c = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print(c[-6:-1])

# Steps: you will use step value to determine the step of the slicing
#return every other value from index 1 to 5
import numpy as np
d = np.array([1, 2, 3, 4, 5, 6, 7]) 
print(d[1:5:2]) 

# Now return every other number from the entire array
import numpy as np
e = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9]) 
print(e[::2])  

# slicing 2-D Array - print 7, 8, 9
import numpy as np
f = np.array([[1, 2, 3, 4, 5],[6, 7, 8, 9, 10]])
print(f[1,1:4])

# another example  
import numpy as np
g = np.array([[1, 2, 3, 4, 5],[6, 7, 8, 9, 10]])
print(g[0:2, 2])

# another example 2-D - print from both, index 1:4
import numpy as np
f = np.array([[1, 2, 3, 4, 5],[6, 7, 8, 9, 10]])
print(f[0:2, 1:4])





