def create_phone_number(numbers: list) -> str:
    """Решение для Задачи 1"""
    if len(numbers) > 0:
        phone = ''
        for i in numbers:
            phone += str(i)
        return f'({phone[0:3]}) {phone[3:6]}-{phone[6:10]}'
    else:
        return None

def duplicate_encode(word: str) -> str:
    """Решение для Задачи 2"""
    duplicates = []
    singles = []
    result = []

    for i in word.lower():
        if i in singles and i not in duplicates:
            duplicates += i
        else:
            singles += i

    for i in word.lower():
        if i in duplicates:
            result += ')'
        else:
            result += '('

    return ''.join(result)

def is_valid_walk(direction: list) -> bool:
    """Решение для Задачи 3"""
    count = 0
    if len(direction) > 0:
        for i in direction:
            if i == 'n':
                count += 1
            elif i == 's':
                count -= 1
            elif i == 'w':
                count += 1
            elif i == 'e':
                count -= 1

        if len(direction) == 10 and count == 0:
            return True
        elif len(direction) > 10 and count == 0:
            return False
        elif len(direction) <= 10 and count != 0:
            return False
    else:
        return None

def move_zeros(numbers: list) -> list:
    """Решение для Задачи 4"""
    zero_list = []
    just_numbers = []
    for i in numbers:
        if i == 0:
            zero_list.append(i)
        else:
            just_numbers.append(i)
    for x in zero_list:
        just_numbers.append(x)
    return just_numbers

def find_uniq(numbers: list):
    """Решение для Задачи 5"""
    first_try = []
    count = []
    for i in range(len(numbers)):
        if numbers[0] == numbers[i]:
            first_try.append(numbers[i])
        else:
            count.append(numbers[i])
    return count[0]
