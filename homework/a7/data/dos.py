#!/usr/bin/env python

import matplotlib.pyplot as plt

with open('TDOS', 'r') as f:
    jar = f.readlines()

E = []; DOS = []; ITNOS = []
for line in jar:
    tmp = line.split()
    E.append(float(tmp[0]))
    DOS.append(float(tmp[1]))
    ITNOS.append(float(tmp[2]))

plt.plot(E, DOS)
plt.show()
