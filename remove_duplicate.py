def remove_duplicate(number):
    unique = []

    for num in number:
        if num not in unique:
            unique.append(num)

    return unique

number = [1,1,2,2,2,3,3,33,44,4,4,4,4,5,5,5,6,6,6,7,7,7]
result = remove_duplicate(number)
print(result)        



def remove_duplicate(number):
    return list(set(number))
number = [1,2,3,3,2,1]
result = remove_duplicate(number)
print(result)
     