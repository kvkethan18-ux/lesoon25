input('XOR all - pairs cancel 2 odd occurring numbers will remain. press enter ')
print('  [1, 4, 3, 3] XORof  all: ', 1^4^3^3, '   binary: ', bin(1^4^3^3)[2:])
print('  split bit 1 -> group A (bit 0 ON): 1 group B (bit 0 OFF): 4')

n = int(input('enter a number try ( 6 or 7): '))
guess = input('is bit 0 of' + str(n) + 'ON (yes/no)?')
if n & 1:
    print(n, 'binary:  ', bin(n)[2:], " bit 0 on group A", 'your guess:  ', guess)
else:
    print(n, 'binary:  ', bin(n)[2:], " bit 0 on group B", 'your guess:  ', guess)