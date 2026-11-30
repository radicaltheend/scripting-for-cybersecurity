def invert_dict(d):
	return {v: k for k, v in d.items()}

print(invert_dict({'a': 1, 'b': 2}))
print(invert_dict({'admin': 'S001', 'guest': 'S002'}))
print(invert_dict({}))

"""
{1: 'a', 2: 'b'}
{'S001': 'admin', 'S002': 'guest'}
{}
"""
