#!/bin/python3

import math
import os
import random
import re
import sys

def countResponseTimeRegressions(responseTimes):
    # Write your code here
    prev_vaules = []
    count = 0
    for item in responseTimes:
        if len(prev_vaules) == 0:
            prev_vaules.append(item)
        else:
            avg = sum(prev_vaules) / len(prev_vaules)
            prev_vaules.append(item)
            if avg < item:
                count += 1
    return count

if __name__ == '__main__':
    responseTimes_count = int(input().strip())

    responseTimes = []

    for _ in range(responseTimes_count):
        responseTimes_item = int(input().strip())
        responseTimes.append(responseTimes_item)

    result = countResponseTimeRegressions(responseTimes)

    print(result)
