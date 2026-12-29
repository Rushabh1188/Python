even = lambda no: (no % 2 == 0)

def main():

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    result = list(filter(even, numbers))

    print("Even numbers are:", result)


if __name__ == "__main__":
    main()