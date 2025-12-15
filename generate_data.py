import random
import string

def random_text():
    text = ''.join(random.choices(string.ascii_letters, k=8))

    if random.random() < 0.3:
        text += ',extra'

    if random.random() < 0.2:
        text += '"quoted"'

    return text


with open('test.csv', 'w', encoding='utf-8') as f:
    for _ in range(10000):
        row = [random_text() for _ in range(5)]
        f.write(','.join(row) + '\n')
