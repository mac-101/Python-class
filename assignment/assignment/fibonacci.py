b(n):
    a = 0
    b =1
    if n<= 0:
        print('')

    elif n == 1:
        print(a)
    else:                
        # my_fibseq = [a, b]
        print(a, b, end=' ')
        for i in range(2, n):
            c = a + b
            a = b
            b = c
            print(c, end=' ')



fib_num = int(input('Enter the number you wish to check: '))


print('the fibonacci sequence is: ', end='')
fib(fib_num)
