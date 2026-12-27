def reverse_list(number):
    reversed = int(str(number)[::-1])
    return reversed


print(reverse_list(12345))


def reverse_list(number):
    reverse = []

    for num in number:
        reverse.insert(0,num)

    return reverse

number = [1,2,3,4,5,6,7,8]
result = reverse_list(number)
print(result)


def reverse_string(text):
    new_string = []

    for char in text:
        new_string.insert(0, char)
    return "".join(new_string)

text = "python"
result = reverse_string(text)
print(result)    


def reverse_string(text):
    words = text.split()
    reverse = []

    for char in words:
        reverse.insert(0, char)
    return " ".join(reverse)

text = "best is harver"
result = reverse_string(text)
print(result)    