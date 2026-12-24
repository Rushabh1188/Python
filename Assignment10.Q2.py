def main():
    num = int(input("Enter a number: "))

    sum = 0

    for i in range(1, num + 1):
        sum = sum + i

    print("Sum of natural numbers =", sum)


if __name__ == "__main__":
    main()