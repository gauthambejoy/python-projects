file_name=input("Enter the file name:")

file=open(file_name,"r")
text=file.read()
file.close()

words=text.split()
word_freq={}

for word in words:
    if word in word_freq:
        word_freq[word] = word_freq[word]+1
    else:
        word_freq[word] = 1

for word,count in word_freq.items():
    print(f"{word:15} : {count}")
