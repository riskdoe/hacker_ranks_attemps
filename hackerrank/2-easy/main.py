#!/bin/python3

import math
import os
import random
import re
import sys



#
# Complete the 'findSmallestMissingPositive' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY orderNumbers as parameter.
#

def findSmallestMissingPositive(orderNumbers):
    
    #sort the array
    for i in range(len(orderNumbers)):
        if orderNumbers[i] > 0:
            vaule = orderNumbers[i]
            orderNumbers[i], orderNumbers[vaule - 1]  = orderNumbers[vaule - 1], orderNumbers[i]
    print(orderNumbers)
    
    #find the missing num
    
    for i in range(len(orderNumbers)):
        if i+1 != orderNumbers[i]:
            print(f"missing slot = {i} , {orderNumbers[i]}")
            return i+1
    

if __name__ == '__main__':
    orderNumbers_count = int(input().strip())

    orderNumbers = []

    for _ in range(orderNumbers_count):
        orderNumbers_item = int(input().strip())
        orderNumbers.append(orderNumbers_item)

    result = findSmallestMissingPositive(orderNumbers)

    print(result)
