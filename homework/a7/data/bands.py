#!/usr/bin/env python

import matplotlib.pyplot as plt

with open('EIGENVAL', 'r') as f:
    jar = f.readlines()

Ef = 1.91899246
x = []; y = [[] for i in range(16)]
for n in range(50):
    if n < 25:
        coord = (0.5 - float(jar[7+18*n].split()[0])) / 3**0.5
    else:
        coord = float(jar[7+18*n].split()[0]) / 2**0.5 + 1/3**0.5/2
    x.append(coord)
    for i in range(16):
        y[i].append(float(jar[7+18*n+i+1].split()[1])-Ef)

plt.figure(figsize=(5,4))
for i in range(16):
    plt.plot(x, y[i], color=plt.cm.jet(i/15))
#plt.hlines(0, 0, (3**0.5 + 2**0.5)/2, linestyles='dashed')
plt.vlines(1/3**0.5/2, -15, 20, color='k', linestyles='solid')

plt.xticks([0,1/3**0.5/2,(1/3**0.5 + 1/2**0.5)/2], ['L', r'$\Gamma$', 'X'])
plt.xlim(0, (1/3**0.5 + 1/2**0.5)/2)
plt.ylim(-15, 20)
#plt.ylim(-5, 8)
plt.ylabel(r'E-E$_f$ (eV)')
plt.tight_layout()
plt.savefig('bands.pdf')
