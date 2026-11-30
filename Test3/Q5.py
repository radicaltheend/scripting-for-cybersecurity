def count_words(text):
	count = {}
	for w in text.lower().split():
		count[w] = count.get(w, 0) + 1
	return count

print(count_words("The cat and the hat"))
print(count_words(""))

"""
{'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
{}
"""
