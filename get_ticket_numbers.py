import random


def get_ticket_numbers(min_num, max_num, quantity):
    if (
        min_num < 1
        or max_num > 1000
        or min_num > max_num
        or quantity <= 0
        or quantity > (max_num - min_num + 1)
    ):
        return []

    numbers = set()
    while len(numbers) < quantity:
        numbers.add(random.randint(min_num, max_num))

    return sorted(numbers)

#print (get_ticket_numbers(1, 500, 5))