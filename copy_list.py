def copy_lists(number):
    copied = number.copy()
    return copied

number = [1,2,34,5,6,7]
new_list = copy_lists(number)
print("original_list", number)
print("copy_list", new_list)


def copy_dict(data):
    copied = data.copy()
    return copied

data = {
    "name":"ram",
    "city":"delhi",
    "age":27
}

new_dict = copy_dict(data)
print("original_dict", data)
print("copy_dict", new_dict)