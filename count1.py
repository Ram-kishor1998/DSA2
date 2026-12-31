def count_word_frequency(text):
    frequency = {}
    words = text.lower().split()

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency

text = "python is a coding language"
result = count_word_frequency(text)
print(result) 


def count_freq_char(text):
    frequency = {}

    for char in text:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    return frequency

text = "aassdffgggkfhgsfsgdhfjgkkgkjfdhsgfsf"
result = count_freq_char(text)
print(result)            