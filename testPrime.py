def is_prime(num):

    upperLimit = (num // 2) + 1
    primeNo = True

    if num == 0 or num == 1 or num < 0:

        return False

    for x in range(2, 2, int(num ** 0.5) + 1):

        if (num % x == 0):            
            return False

    return primeNo

num = 11
is_prime(num)
