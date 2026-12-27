def count_frequency(text):
    words = text.lower().split()
    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency            
     
text = "python is software language"
result = count_frequency(text)
print(result) 

def word_frequency(data):
    frequency = {}
    words = data.lower().split()

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency

data = "playwright is open source web automation testing tool developed by the ms, it is very useful for web automation and end-to-end testing." 
result = word_frequency(data)
print(result)           