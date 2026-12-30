def find_second_largest(number):

    largest = max(number)
    number.remove(largest)
    second = max(number)
    
    return second

number = [1,23,3,4,56,4]
result = find_second_largest(number)
print(result)


def find_second_largest(number):
    number.sort()

    if len(number) < 2:
        return None

    return number[-2]

number = [1,2,3,4,5,67]
result = find_second_largest(number)
print(result)