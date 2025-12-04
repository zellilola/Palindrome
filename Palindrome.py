word = list(input())
length = len(word)
word2 = list(word)
i = 0
for c in word:
    word2[length-i-1] = c
    i += 1

print(word2)

if (word2 == word):
    print('Палиндром')
else:
    print('Не палиндром')
