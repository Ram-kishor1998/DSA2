def rotate_list(number,k):

    for num in range(k):
        last = number.pop()
        number.insert(0,last)

    return number

number = [1,2,3,4,5,67]
result = rotate_list(number,3)
print(result)    