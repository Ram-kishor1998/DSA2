def reverse_list(number):
    reverse = int(str(number)[::-1])
    return reverse

print(reverse_list(12345))


def reverse_lists(number):
    reverse = []

    for num in number:
        reverse.insert(0,num)
    return reverse

number = [1,2,3,4,5,5,6]
result = reverse_lists(number)
print(result)    



def reverse_words(text):
    words = text.split()
    reverse = []

    for char in words:
        reverse.insert(0,char)

    return " ".join(reverse)

text = "python is coding lagunage"
result = reverse_words(text)
print(result)    
