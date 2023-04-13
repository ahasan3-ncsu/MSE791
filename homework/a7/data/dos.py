#!/usr/bin/env python

import matplotlib.pyplot as plt

with open('TDOS', 'r') as f:
    jar = f.readlines()

Ef = 1.91899246
E = []; DOS = []; ITNOS = []
for line in jar:
    tmp = line.split()
    E.append(float(tmp[0])-Ef)
    DOS.append(float(tmp[1]))
    ITNOS.append(float(tmp[2]))

plt.figure(figsize=(5,4))
plt.plot(E, DOS, c='teal')
plt.xlabel(r'E-E$_f$ (eV)')
plt.ylabel('DOS')
plt.xlim(-14, 10)
plt.ylim(0, 8)
plt.tight_layout()
plt.savefig('dos.pdf')
