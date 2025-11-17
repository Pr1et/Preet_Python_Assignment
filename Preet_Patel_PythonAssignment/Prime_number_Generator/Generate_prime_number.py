from math import isqrt

def prime_till_number(n):
    if n < 2:  # To return the empty list for value less than 2
        return []
    # To create the list with value True
    is_prime = [True] * (n+1)
    is_prime[0] = False
    is_prime[1] = False
    # use it to reduce iterations
    for i in range(2, int(isqrt(n))+1):
        if is_prime[i]:
            for num in range(i*i, n+1, i):
                is_prime[num] = False

    return [i for i in range(2,n+1) if is_prime[i]]

n = int(input("Enter the Number :")) #To take the output from the user
print(f"Prime Number till {n} - {prime_till_number(n)}")

