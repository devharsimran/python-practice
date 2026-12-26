def add_greetings(values):
    values[0].append('hi')

greetings = (['hello'],)
original_list = greetings[0]

add_greetings(greetings)
print(greetings)
print(greetings[0] is original_list)
print(greetings[0])
print(5 is 2)