from functools import reduce

maximum = lambda x, y: (x if x > y else y)

def main():

    numbers = []

    size = int(input("Enter how many numbers: "))

    for i in range(size):
        no = int(input("Enter number: "))
        numbers.append(no)

    if size > 0:
        result = reduce(maximum, numbers)
        print("Maximum number is:", result)
    else:
        print("Please enter at least one number.")


if __name__ == "__main__":
    main()