#!/usr/bin/env python

import sys
import matplotlib.pyplot as plt

file = sys.argv[1]

with open(file, 'r') as f:
    jar = f.readlines()

x = []; y = []
for line in jar[1:]:
    tmp = line.split(',')
    x.append(float(tmp[0]))
    y.append(float(tmp[1]))

plt.figure(figsize=(5,4))
plt.scatter(x, y, c='peru')
plt.plot(x, y, c='teal')
#plt.xlabel('ENCUT (eV)')
plt.xlabel(r'K-point mesh ($j \times j \times j$)')
plt.ylabel('Energy (eV)')
plt.tight_layout()
plt.savefig('conv.pdf')
