#!/usr/bin/env python

import sys
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

file = sys.argv[1]

with open(file, 'r') as f:
    jar = f.readlines()

jar = jar[1:]

a = []; E = []
for line in jar:
    tmp = line.split(',')
    a.append(float(tmp[0]))
    E.append(float(tmp[1]))

# 1/4 for fcc, 1/2 for bcc, and 1 for sc
if 'fcc' in file:
    k = 1/4
elif 'bcc' in file:
    k = 1/2
elif 'sc' in file:
    k = 1
print(k)
V = [k * x**3 for x in a]

# EOS
def energ(v, e0, v0, b0, b0p):
    vv = (v0 / v)**(2/3)
    return e0 + 9*v0*b0/16 * ((vv-1)**3 * b0p + (vv-1)**2 * (6-4*vv))

ini = [-6.85, 40, 0.5, 2]
p, c = curve_fit(energ, V, E, p0=ini)
pred = [energ(x, *p) for x in V]
print(p)

plt.figure(figsize=(5,4))
plt.scatter(V, E, c='peru', label='Data')
plt.plot(V, pred, c='teal', label='B-M EOS')

plt.xlabel(r'Volume per formula unit ($\AA^3$)')
plt.ylabel('Energy per formula unit (eV)')
plt.legend()
plt.tight_layout()
plt.savefig(f'{file[:-4]}.pdf')
