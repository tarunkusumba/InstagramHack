def GCC(x):
    for i in range(0, 10):
        #print("i")
        if x == i:
            return True

    if x == 139:
        return 'BOB'

    elif x == 200:
        return 'TOM'

    else:
        return False



gcc = GCC(200)
print(gcc)


