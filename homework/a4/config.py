import numpy as np
# Divisions for real space mesh
S = np.array([30,30,30])

# Setup real space dimesnion of supercell; cubic with lengths in bohr along diagonal
R = np.array([6,6,6])
R = np.diag(R)

# Form the M matrix
ms = np.arange(np.prod(S)) 
m1 = np.remainder(ms,S[0])
m2 = np.remainder(np.floor(ms/S[0]),S[1])
m3 = np.remainder(np.floor(ms/(S[0]*S[1])),S[2])

M = np.column_stack((m1,m2,m3))

# From the N matrix
n1 = m1-np.greater(m1,S[0]/2)*S[0]
 # ADD your code for n2,n3, and N from the Poisson assignment

# Set up real space sample points

#ADD your code for r from the previous assignment

# Set up reciprocal lattice vectors

#ADD your code for G from the previous assignment

# Square of the reciprocal vector, summed over the second dimension of the array

#ADD your code for G2 from the previous assignment

# Calculate delta r from the center of the cell

# ADD your code for dr from the previous assignment


