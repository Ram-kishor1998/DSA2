def find_non_repeating(s):

    for char in s:
        if s.count(char) == 1:
            return char

s = "swiss"
result = find_non_repeating(s)
print(result)


def find_non_repeating(s):
    lists = []

    for char in s:
        if s.count(char) == 1:
            lists.append(char)

    return lists

s = "swiss"
result = find_non_repeating(s)
print(result)        

    
