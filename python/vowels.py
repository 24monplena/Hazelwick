message = input("Enter a short message: ")
length = len(message)
index = 0
count = 0
while index < length:
    if message[index] == "a" or message[index] == "e" or message[index] == "i" or message[index] == "o" or message[index] == "u":
        count += 1
    index += 1
print(count)