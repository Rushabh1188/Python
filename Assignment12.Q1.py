def vowel(char):
    if (char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u'):
        print("The character is a vowel.")
    else:
        print("The character is not a vowel.")


def main():
    result = input("Enter a character: ")
    vowel(char=result)


if __name__ == "__main__":
    main()