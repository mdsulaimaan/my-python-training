reverse_dict={}
dict1={'a': 1, 'b': 2, 'c': 3}
for key, value in dict1.items():
    reverse_dict[value]=key
print(reverse_dict)
