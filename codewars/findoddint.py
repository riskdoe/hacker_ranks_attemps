def find_it(seq):
    countsdic = {}

    for item in seq:
        countsdic[item] = seq.count(item)
    
    for num,count in countsdic.items():
        # work out if even or odd
        # we assume thers only 1 odd item in list so break when we find it
        rem = count % 2
        if rem != 0:
            return num
        
    return None
