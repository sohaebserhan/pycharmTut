#this is new functions



def fab(num)->int:
    print(f"num is {num}")
    if num <=1:
        return 1
    new_num = fab(num-1) + fab(num-2)
    print(f"new_num is {new_num}")
    return new_num