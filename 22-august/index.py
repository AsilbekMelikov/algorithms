





array = ['h', 'word', 'salom']


from collections import Counter

counter = Counter()

for i in array:

    if i in counter:
        break
    counter[i] += 1

# no break, else works
else:
    print('for else is working')


from collections import Counter

counter = Counter({'L': 2, 'H': 1, 'C': 1})
print('identify counter length ', len(counter))

# counter['W'] -= 1
another_counter = Counter({'L': 1, 'H': 1, 'C': 1})
print('counter', counter== another_counter)
counter['C'] -= 1
print('counter', counter)
print('unknown value ', counter['T'])
