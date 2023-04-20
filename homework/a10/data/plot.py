#!/usr/bin/env python

import sys
import matplotlib.pyplot as plt

file = sys.argv[1]
with open(file, 'r') as f:
    jar = f.readlines()

coord = []; energ = []
for line in jar:
    tmp = line.split()
    coord.append(float(tmp[1]))
    energ.append(float(tmp[2]))

plt.figure(figsize=(5,4))
plt.scatter(coord, energ, c='peru', label='data')
plt.plot(coord, energ, c='teal')
plt.xlabel(r'Reaction coordinate ($\AA$)')
plt.ylabel(r'$\Delta$E (eV)')
plt.legend()
plt.tight_layout()
plt.savefig('flip.pdf')
