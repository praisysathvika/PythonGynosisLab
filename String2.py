def reverse_words(s):
    return ' '.join(word[::-1] for word in s.split())


s = "Python is awesome"
print(reverse_words(s)) 