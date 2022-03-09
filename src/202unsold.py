#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## delivery [WSL: Ubuntu]
## File description:
## 201yams
##

import math
import sys

#def permutation(nbr):
#    res = 1
#    for i in range(nbr, 0, -1):
#        res *= i
#    return res
#
#def combinations(n, k):
#    res = permutation(n) / (permutation(k) * permutation(n - k))
#    return res
#
#def binomial(n, k):
#    res = (combinations(n, k) * pow(1/6, k)) * pow(5/6, n - k)
#    return res

def ex1(a, b, x, y):
    res = ((a - x) * (b - y)) / ((5 * a - 150) * (5 * b - 150))
    return res

def proba(x):
    if x < 2 or x > 12:
        return 0
    res = 0
    for i in range (0, x - 1):
        res += 1/36
    return res

#def joint(x, y):


def marginal(a, b, x):
    return x


def is_number(argv):
    numbers = "0123456789"
    count = 0;

    for i in range(0, len(argv)):
        for j in range(0, len(numbers)):
            if (argv[i] == numbers[j]):
                count += 1
        if count == 0:
            return 84
        count = 0
    return 0

def main(argv):
    if (len(argv) != 3):
        print("Wrong number of arguments")
        exit(84);
    if is_number(argv[1]) == 84 and is_number(argv[2]) == 84:
        print("Wrong arguments")
        exit(84)
    if int(argv[1]) <= 0 or int(argv[2]) <= 0:
        exit(84)
    #i = proba(5)
    #print(i)
if (__name__ == "__main__"):
    main(sys.argv)