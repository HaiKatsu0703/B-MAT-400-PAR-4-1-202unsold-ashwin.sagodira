#!/usr/bin/env python3
##
## EPITECH PROJECT, 2022
## delivery [WSL: Ubuntu]
## File description:
## 201yams
##

import math
import sys

list = []

def joint_proba(a, b, x, y):
    res = ((a - x) * (b - y)) / ((5 * a - 150) * (5 * b - 150))
    return res

def proba(x):
    #if x < 2 or x > 12:
    #    return 0
    res = 0
    for i in range (1, x):
        res += 1/36
    return res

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

def fill_list(x, y):
    new_list = []
    for i in range (1, 6):
        for j in range (1, 6):
            new_list.append(joint_proba(x, y, j * 10, i * 10))
        list.append((new_list[0], new_list[1], new_list[2], new_list[3], new_list[4], new_list[0] + new_list[1] + new_list[2] + new_list[3] + new_list[4]))
        new_list.clear()

def first_print():
    a = list[0][0] + list[1][0] + list[2][0] + list[3][0] + list[4][0]
    b = list[0][1] + list[1][1] + list[2][1] + list[3][1] + list[4][1]
    c = list[0][2] + list[1][2] + list[2][2] + list[3][2] + list[4][2]
    d = list[0][3] + list[1][3] + list[2][3] + list[3][3] + list[4][3]
    e = list[0][4] + list[1][4] + list[2][4] + list[3][4] + list[4][4]
    f = list[0][5] + list[1][5] + list[2][5] + list[3][5] + list[4][5]
    list.append((a, b, c, d, e, f))
    print("--------------------------------------------------------------------------------")
    print("\tX=10\tX=20\tX=30\tX=40\tX=50\tY law")
    for i in range(0, 5):
        print("Y=" + str(i) + "\t" + "{:.3f}".format(round(list[i][0], 3)) + "\t" + "{:.3f}".format(round(list[i][1], 3)) +
        "\t" + "{:.3f}".format(round(list[i][2], 3)) + "\t" + "{:.3f}".format(round(list[i][3], 3)) + "\t" +
        "{:.3f}".format(round(list[i][4], 3)) + "\t" + "{:.3f}".format(round(list[i][5], 3)))
    print("X law\t" + "{:.3f}".format(round(a, 3)) + "\t" + "{:.3f}".format(round(b, 3)) + "\t" + "{:.3f}".format(round(c, 3))
    + "\t" + "{:.3f}".format(round(d, 3)) + "\t" + "{:.3f}".format(round(e, 3)) + "\t" + "{:.3f}".format(round(f, 3)))

def second_print():
    a = list[0][0]
    b = list[0][1] + list[1][0]
    c = list[2][0] + list[1][1] + list[0][2]
    d = list[1][1] + list[0][2] + list[2][0]
    e = list[4][0] + list[3][1] + list[2][2] + list[1][3] + list[0][4]
    f = list[4][1] + list[3][2] + list[2][3] + list[1][4]
    g = list[4][2] + list[3][3] + list[2][4]
    print("--------------------------------------------------------------------------------")
    print("z\t20\t30\t40\t50\t60\t70\t80\t90\t100")
    print("p(Z=z)\t" + "{:.3f}".format(round(a, 3)) + "\t" + "{:.3f}".format(round(b, 3))
    + "\t" + "{:.3f}".format(round(c, 3)) + "\t" + "{:.3f}".format(round(d, 3)) + "\t" + "{:.3f}".format(round(e, 3)) + "\t" +
    "{:.3f}".format(round(f, 3)) + "\t" + "{:.3f}".format(round(g, 3)) + "\t" + "{:.3f}".format(round(list[4][3] + list[3][4], 3)) + "\t" + "{:.3f}".format(round(list[4][4], 3)))

def third_print():
    a = 10 * list[5][0] + 20 * list[5][1] + 30 * list[5][2] + 40 * list[5][3] + 50 * list[5][4]
    b = 10 * list[0][5] + 20 * list[1][5] + 30 * list[2][5] + 40 * list[3][5] + 50 * list[4][5]
    c = (pow((10 - a), 2)) * list[5][0] + (pow((20 - a), 2)) * list[5][1] + (pow((30 - a), 2)) * list[5][2] + (pow((40 - a), 2)) * list[5][3] + (pow((50 - a), 2)) * list[5][4]
    d = pow((10 - b), 2) * list[0][5] + pow((20 - b), 2) * list[1][5] + pow((30 - b), 2) * list[2][5] + pow((40 - b), 2) * list[3][5] + pow((50 - b), 2) * list[4][5]
    print("--------------------------------------------------------------------------------")
    print("expected value of X:\t" + "{:.1f}".format(round(a, 1)))
    print("variance of X:\t\t" + "{:.1f}".format(round(c, 1)))
    print("expected value of Y:\t" + "{:.1f}".format(round(b, 1)))
    print("variance of Y:\t\t" + "{:.1f}".format(round(d, 1)))
    print("expected value of Z:\t" + "{:.1f}".format(round(a + b, 1)))
    print("variance of Z:\t\t" + "{:.1f}".format(round(c + d, 1)))
    print("--------------------------------------------------------------------------------")

def main(argv):
    if (len(argv) != 3):
        print("Wrong number of arguments")
        exit(84);
    if is_number(argv[1]) == 84 and is_number(argv[2]) == 84:
        print("Wrong arguments")
        exit(84)
    if int(argv[1]) <= 0 or int(argv[2]) <= 0:
        exit(84)
    fill_list(int(argv[1]), int(argv[2]))
    first_print()
    second_print()
    third_print()

if (__name__ == "__main__"):
    main(sys.argv)


44 + 5 + 36 + 302 