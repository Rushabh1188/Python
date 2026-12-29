

addition = lambda x, y: x + y

def main():

    numbers = []

    size = int(input("Enter how many numbers: "))

    for i in range(size):
        no = int(input("Enter number: "))
        numbers.append(no)

    result = reduce(addition, numbers)

    print("Original list:", numbers)
    print("Addition of all elements is:", result)


if __name__ == "__main__":
    main()