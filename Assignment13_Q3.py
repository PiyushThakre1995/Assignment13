def is_perfect(n):
    sum_divisors = 0
    for i in range(1, n):
        if n % i == 0:   # check divisor
            sum_divisors= sum_divisors+i
    return sum_divisors == n

def main():
    num = int(input("Enter a number: "))
    if is_perfect(num):
        print(num, "is a perfect number.")
    else:
        print(num, "is not a perfect number.")

if __name__ == "__main__":
    main()