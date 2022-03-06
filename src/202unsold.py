#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## delivery [WSL: Ubuntu]
## File description:
## 201yams
##

import math
import sys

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
if (__name__ == "__main__"):
    main(sys.argv)