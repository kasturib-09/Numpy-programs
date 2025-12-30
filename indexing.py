# 1-D Array indexing is the same as accessing an aray element. start with 0, second 1
import numpy as np
a=np.array([1, 2, 3, 4])
print(a[1])

# we can get the third and forth elements from adding them
import numpy as np
a=np.array([1, 2, 3, 4])
print(a[1]+ a[3]) 

# Accessing the 2-D - it is like a rows and columns.
import numpy as np
b=np.array([[1, 2, 3, 4, 5],[6, 7, 8, 9, 10]])
#print('2nd element in the 1st row is', b[0, 1]) 
print('5th element in the 2nd row is', b[1, 4]) 


# accessing the 3-D - same as accessing
import numpy as np
c=np.array([[[1, 2, 3],[4, 5, 6]],[[7, 8, 9],[10, 11, 12]]])
print(c[0, 1, 2])
