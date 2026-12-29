square = lambda no: no ** 2

def main():

    no = [1, 2, 3, 4, 5]

    result = list(map(square, no))

    print("Square is:", result)


if __name__ == "__main__":
    main()