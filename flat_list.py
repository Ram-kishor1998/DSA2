def flatten_lists(number):
    flat_list = []

    for num in number:
        if isinstance(num, list):
            flat_list.extend(flatten_lists(num))
        else:
            flat_list.append(num)

    return flat_list

number = [1,2,3,4,[5,6,[7,8,[9]]]]
result = flatten_lists(number)
print(result)   


def flatten_lists(number,depth):
    flat_list = []

    for num in number:
        if isinstance(num,list) & depth > 0:
            flat_list.extend(flatten_lists(num,depth = depth - 1))
        else:
            flat_list.append(num)

    return flat_list

number = [1,2,3,4,[5,6,[7,8,[9]]]]
result = flatten_lists(number, 3)
print(result)            