from functools import reduce

sentence = "Data Science is fun and Data Analysis is powerful if data is understood well."

# 1) Create list of words
words = sentence.replace(".", "").split()
print("1) Words:", words)

# 2) Convert to lowercase
lower_words = list(map(lambda w: w.lower(), words))
print("\n2) Lowercase:", lower_words)

# 3) Dictionary {word: count}
word_count = reduce(
    lambda acc, w: {**acc, w: acc.get(w, 0) + 1},
    lower_words,
    {}
)
print("\n3) Word count:", word_count)

# 4) Most common word
most_common = max(word_count.items(), key=lambda item: item[1])
print("\n4) Most frequent word:", most_common)

# 5) Words with more than 3 letters
filtered_words = list(filter(lambda w: len(w) > 3, lower_words))
print("\n5) Filtered (len > 3):", filtered_words)
