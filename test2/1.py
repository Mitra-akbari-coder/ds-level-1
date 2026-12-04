message_text = input("Enter your message: ")

message_text = message_text.replace('"', '')
message_text = message_text.lower()

list_words = message_text.split()

count_of_words = {}

for word in list_words:
    if word in count_of_words:
        count_of_words[word] += 1
    else:
        count_of_words[word] = 1

print(count_of_words)