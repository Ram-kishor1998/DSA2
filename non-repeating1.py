def non_repeating(s):
    for char in s:
        if s.count(char) == 1:
            return char

s = "swiss"
result = non_repeating(s)
print(result) 


def non_repeating(s):
    new_list = []

    for char in s:
        if s.count(char) == 1:
            new_list.append(char)

    return new_list

s = "swiss"
result = non_repeating(s)
print(result)        