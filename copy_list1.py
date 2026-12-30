def copy_lists(number):
    copied = number.copy()
    return copied

number = [1,2,3,4,5,6,7]
new_lists = copy_lists(number)
print("original_list:", number)
print("copy_list:", new_lists)


def copy_dict(data):
    copied = data.copy()
    return copied

data = {
    "name":"ram",
    "age":23,
    "city":"delhi"
}

new_dict = copy_dict(data)
print("original_dict:", data)
print("copy_dict:",new_dict)