def check_distance (filename):
    indexes = {}
    for val, key in enumerate('roygbv'):
        indexes[key] = val
    pointer = 'r'
    solution = 0
    with open(filename) as f:
        for operation in f.readline().strip():
            if indexes[operation] > indexes[pointer] :
                solution += indexes[operation]-indexes[pointer]
                pointer = operation
            else :
                solution += (len(indexes)-indexes[pointer])+indexes[operation]
                pointer = operation
    print(solution)

check_distance('20261202.1.txt')

