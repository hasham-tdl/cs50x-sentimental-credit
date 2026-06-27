from cs50 import get_int


def main():
    card = str(get_int("Number: "))
    length = len(card)

    if length == 15 and ((str(card))[1] == '4' or (str(card))[1] == '7') and (str(card))[0] == '3' and check_sum(card):
        print("AMEX")

    elif (length == 13 or length == 16) and (str(card))[0] == '4' and check_sum(card):
        print("VISA")

    elif length == 16 and (str(card))[0] == '5' and 1 <= int((str(card))[1]) <= 5 and check_sum(card):
        print("MASTERCARD")

    else:
        print("INVALID")


def check_sum(card):
    n = 0
    card = card[::-1]  # Reverse the card number for easier indexing

    for s in range(len(card)):
        digit = int(card[s])
        if s % 2 == 1:  # Multiply every other digit by 2, starting from the second-to-last
            digit *= 2
            if digit > 9:
                digit = int(str(digit)[0]) + int(str(digit)[1])
        n += digit

    return n % 10 == 0


main()
