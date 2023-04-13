#!/usr/bin/env python

Ebulk = -.27345639E+01

with open('energ.csv', 'r') as f:
    jar = f.readlines()

for line in jar[1:]:
    tmp = line.split(',')
    n = float(tmp[1])
    a = float(tmp[2])
    E = float(tmp[3])
    se = 1/2/a * (E - n*Ebulk)
    print(f'{tmp[0]} SE: {se}')
