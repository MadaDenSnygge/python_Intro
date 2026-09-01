import math
def modulo(num1,num2):
    if num1 > num2:
        print(math.floor(num1/num2), num1 % num2)
    else:
        print(math.floor(num2/num1),num2 % num1)

def sgd(num1, num2):
    big_number = 0
    small_number = 0
    if num1 > num2:
        big_number = num1
        small_number = num2
    else:
        big_number = num2
        small_number = num1
    rest = 100000
    while True:
        rest = big_number % small_number
        if rest == 0:
            print("Winner:",small_number)
            break
        kvot = math.floor(big_number/small_number)
        big_number = small_number
        small_number = rest
        print(big_number,"*", kvot,"+", small_number)
        

sgd(336, 147)
#modulo(1443,3042)