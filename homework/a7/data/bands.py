#!/usr/bin/env python

import matplotlib.pyplot as plt

with open('EIGENVAL', 'r') as f:
    jar = f.readlines()

Ef = 1.91899246
x = []; y = [[] for i in range(16)]
for n in range(50):
    if n < 25:
        coord = (0.5 - float(jar[7+18*n].split()[0])) * 3**0.5
    else:
        coord = float(jar[7+18*n].split()[0]) * 2**0.5 + 3**0.5/2
    x.append(coord)
    for i in range(16):
        y[i].append(float(jar[7+18*n+i+1].split()[1])-Ef)

for i in range(16):
    plt.plot(x, y[i])
plt.show()
