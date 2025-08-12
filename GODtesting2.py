def hi(z):
    one = z.find('1')
    two = z.find('2')
    three = z.find('3')
    four  = z.find('4')
    five = z.find('5')
    #print(one)
    #print(two)
    #print(three)
    #print(four)
    #print(five)

    if (one != -1) and (two != -1) and (three != -1) and (four != -1) and (five != -1):
        print('All no. present')

    elif (one != -1) and ((two != -1) or (three != -1) or (four != -1)) and (five != -1):
        print('beech k teen present h')

    else:
        print('kuch nhi')




hi('125')
