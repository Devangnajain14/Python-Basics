with open('hello.txt', 'w') as f:
    f.write('first line\n')
    f.write('second line\n')
    f.write('third line\n')

with open('hello.txt', 'r') as f:
    for number, line in enumerate(f, start=1):
        print(f'{number}: {line.strip()}')
