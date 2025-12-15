
'''
This is a program that allows for the enshittification and de-enshittification of text.

To enshittify text, the user must enter a spacer amount and a shifter amount.
The spacer amount determines how many junk characters are added between each character of the original text.
The shifter amount determines the initial position of the first character of the original text, all previous characters are junk characters.
The program will then output the enshittified text.

To de-enshittify text, the user must enter the same spacer and shifter amounts used to enshittify the text.
The program will then output the de-enshittified text by reversing the process used to enshittify.
'''

import random as r

CHR_LIST = [chr(val) for val in range(32, 127)]

# autoDocstring my GOAT


def validate_input(text, spacer, shifter):
    """Processes 3 user inputs: text, spacer, and shifter for enshittify and de_enshittify functions.

    Args:
        text (str/list[str]): User input text to process for enshittification or de-enshittification functions.
        spacer (str/int): Spacer amount for enshittification/de-enshittification.
        shifter (str/int): Shifter amount for enshittification/de-enshittification.
        ! Spacer and shifter must be convertible to int. !

    Returns:
        tuple: A tuple containing a processed string of text, spacer as an integer, and shifter as an integer.
        str: An error message string if any input is invalid.
    """

    if isinstance(text, int):
        text = str(text)

    elif isinstance(text, list):
        text = ''.join(text)

    elif not isinstance(text, str):
        raise TypeError("TextError: Text should be convertible to a string.")

    if not text.strip():
        raise ValueError(
            "TextError: Text should contain non-whitespace characters.")

    if not text.isprintable():
        raise ValueError(
            "TextError: Text should only contain printable characters.")

    try:
        spacer = int(spacer)
    except (TypeError, ValueError):
        raise ValueError(
            "SpacerError: Spacer should be an int or string convertible to int.")
    if spacer < 0:
        raise ValueError("SpacerError: Spacer should be a positive integer.")

    try:
        shifter = int(shifter)
    except (TypeError, ValueError):
        raise ValueError(
            "ShifterError: shifter should be an int or string convertible to int.")
    if shifter < 0:
        raise ValueError("ShifterError: Shifter should be a positive integer.")

    return text, spacer, shifter  # Return as a tuple


def enshittify(text, spacer, shifter):
    """Enshittify the given text based on the spacer and shifter values.

    Args:
        text (str): The text to be enshittified. Accepts list[str].
        spacer (int): The amount of junk characters to insert between each character.
        shifter (int): The amount of junk characters to insert at the start.

    Returns:
        str: The enshittified text.
    """

    enshittified_text = []
    for _ in range(shifter):
        enshittified_text.append(r.choice(CHR_LIST))
    for ch in text:
        enshittified_text.append(ch)
        for _ in range(spacer):
            enshittified_text.append(r.choice(CHR_LIST))
    for _ in range(shifter):
        enshittified_text.append(r.choice(CHR_LIST))
    return ''.join(enshittified_text)


def de_enshittify(text, spacer, shifter):
    """De-enshittify the given text based on the spacer and shifter values.

    Args:
        text (str): The text to be de-enshittified. Accepts list[str].
        spacer (int): The amount of junk characters that were inserted between each character.
        shifter (int): The amount of junk characters that were inserted at the start.

    Returns:
        str: The de-enshittified (normal) text.
    """

    de_enshittified_text = []
    index = shifter
    while index < len(text) - shifter:
        de_enshittified_text.append(text[index])
        index += spacer + 1
    return ''.join(de_enshittified_text)


def user_input():
    """Additional function to get user input for text, spacer, and shifter, then call validate_input. Not strictly necessary.

    Returns:
        tuple: A tuple containing processed text, spacer as an integer, and shifter as an integer.
        str: An error message string if any input is invalid.
    """
    try:
        text = input("Enter text: ")
        spacer = input("Enter spacer amount: ")
        shifter = input("Enter shifter amount: ")
    except EOFError:
        raise EOFError("InputError: Unexpected EOF while reading input.")

    return validate_input(text, spacer, shifter)


def main():
    """Internal function to allow direct terminal I/O.
    """

    while True:
        try:
            mode = input(
                "(e)nshittify \n(d)e-enshittify \n(q)uit\n").lower()
        except EOFError:
            print("InputError: Unexpected EOF while reading input.")
            continue

        if mode not in ('e', 'd', 'q'):
            print("Invalid mode. Please choose 'e', 'd', or 'q'.")
            continue

        if mode == 'q':
            print("Exiting program.")
            break

        if mode == 'e':
            try:
                result = user_input()
            except Exception as error:
                print(error)
                continue
            text, spacer, shifter = result
            enshittified_text = enshittify(text, spacer, shifter)
            print(f"Enshittified text: \"{enshittified_text}\"")

        elif mode == 'd':
            try:
                result = user_input()
            except Exception as error:
                print(error)
                continue
            text, spacer, shifter = result
            de_enshittified_text = de_enshittify(text, spacer, shifter)
            print(f"De-enshittified text: \"{de_enshittified_text}\"")


if __name__ == "__main__":
    main()
