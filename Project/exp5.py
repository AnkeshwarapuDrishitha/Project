import numpy as np
rows=3
col2=np.arange(1,2*rows,2)
print(col2)
col1=np.arange(2,2*rows+1,2)
col0=col1*col2
res=np.column_stack((col0,col1,col2))
print(res)