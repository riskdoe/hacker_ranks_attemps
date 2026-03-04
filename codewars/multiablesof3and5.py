def solution(number):
    if number < 0:
        return 0
        
    nums = list(range(number))
    
    matchlist = []

    for num in nums: 
        if num % 3 == 0:
            matchlist.append(num)
            continue
        elif num % 5 == 0:
            matchlist.append(num)
            continue

    total = sum(matchlist)

    return total 