# extract the digits from the number and print it

n = 5873

# storing the value in another variable
num = n

def extract_digits(num):
    while num > 0:
        last_digit = num % 10
        print(last_digit)
        num = num//10



# count the digits

def count_the_digits(n):
    count = 0
    while n>0:
        count+=1
        n=n//10
    return count

print(count_the_digits(547892))

# optimized
from math import *
def count_digits_optimized(num):
    return floor(log10(num)+1)
print(count_digits_optimized(4657923))



# reverse a number and check palindrome

def check_palindrome(num):
    result = 0
    n = num
    while n > 0 :
        ld = n % 10
        result = result * 10 + ld
        n = n // 10
    print(result)
    return num==result

print(check_palindrome(1234))


# Armstrong number

def check_armstrong_number(num):
    n = num
    result = 0
    no_of_digits = len(str(n))

    while n>0:
        ld = n % 10
        result += ld**no_of_digits
        n//=10
    print(result)
    return num == result

print(check_armstrong_number(1532))
