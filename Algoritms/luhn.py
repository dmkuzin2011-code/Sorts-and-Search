def luhn(card_number):
    digits = [int(d) for d in str(card_number)]
    digits.reverse()
    total = 0

    for i, digit in enumerate(digits):
        if i % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit

    return total % 10 == 0
    #O(n)
    #O(n)
