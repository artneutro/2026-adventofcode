
def top_n (n):
    counter = {}
    with open('20261201.1.txt') as f:
        for line in f.readlines():
            value = int(line.strip())
            counter[value] = counter.get(value, 0) + 1
    sorted_counter = sorted(counter.items(), reverse=True, key=lambda x:x[1])
    solution = 1
    for i in range(n):
        solution *= sorted_counter[i][0]
    print(solution)

top_n(3)

