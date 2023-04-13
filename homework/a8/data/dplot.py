#!/usr/bin/env python

import sys
import matplotlib.pyplot as plt

files = sys.argv[1:]

def draw(file):
    with open(file, 'r') as f:
        jar = f.readlines()

    jar = [float(x) for x in jar]

    d = []
    for i in range(len(jar)-1):
        d.append((jar[i+1]-jar[i])*41.6)

    ind = list(range(1, len(d)+1))
    plt.scatter(ind, d, c='peru')
    plt.plot(ind, d, c='teal')
    plt.xlabel(r'$i$')
    plt.ylabel(r'$d_{i,i+1}$ ($\AA$)')
    plt.tight_layout()
    plt.savefig(f"{file[:file.find('.')]}.pdf")
    plt.clf()

def main():
    plt.figure(figsize=(5,4))
    for file in files:
        draw(file)

if __name__ == '__main__':
    main()
