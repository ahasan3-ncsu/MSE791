#!/usr/bin/env python

import sys
import matplotlib.pyplot as plt

file = sys.argv[1]
with open('values.csv', 'r') as f:
    jar = f.readlines()

potim = []; freq = []
for line in jar[1:]:
    tmp = line.split(',')
    potim.append(float(tmp[0]))
    freq.append(float(tmp[2]))

plt.figure(figsize=(5,4))
plt.scatter(potim, freq, c='peru', label='data')
plt.plot(potim, freq, c='teal')
plt.vlines(0.0005, 2120, 2205, colors='k', linestyles=':')
plt.vlines(0.022, 2120, 2205, colors='k', linestyles=':')
plt.annotate('1', (-0.0035, 2190), color='red')
plt.annotate('2', (0.01, 2190), color='red')
plt.annotate('3', (0.04, 2190), color='red')
plt.ylim(2120, 2205)
plt.xlabel(r'Width of displacement ($\AA$)')
plt.ylabel(r'Vibrational Frequency (cm$^{-1}$)')
plt.legend(loc='lower right')
plt.tight_layout()
plt.savefig('vib.pdf')
