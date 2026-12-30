def flat_lists(number):
    new_list = []

    for num in number:
        if isinstance(num,list):
            new_list.extend(flat_lists(num))
        else:
            new_list.append(num)

    return new_list

number = [1,2,3,4,[5,6,[7,8,[9]]]]
result = flat_lists(number)
print(result)  


def flatten_list(number,depth):
    new_list = []

    for num in number:
        if isinstance(num,list) & depth >0:
            new_list.extend(flatten_list (num,depth = depth -1))
        else:
            new_list.append(num)

    return new_list 

number = [1,2,3,4,[5,6,[7,8,[9]]]]
result = flatten_list(number,3)
print(result)   
