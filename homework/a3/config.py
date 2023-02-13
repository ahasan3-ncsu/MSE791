import numpy as np
# Divisions for real space mesh
S = np.array([3,2,1])

# Form the M matrix
ms = np.arange(np.prod(S)) 
m1 = np.remainder(ms,S[0])
m2 = np.remainder(np.floor(ms/S[0]),S[1])
m3 = np.remainder(np.floor(ms/(S[0]*S[1])),S[2])

M = np.column_stack((m1,m2,m3))

# From the N matrix
n1 = m1-np.greater(m1,S[0]/2)*S[0]

# Set up real space sample points


# Set up reciprocal lattice vectors


# Square of the reciprocal vector, summed over the second dimension of the array


# Calculate delta r from the center of the cell

