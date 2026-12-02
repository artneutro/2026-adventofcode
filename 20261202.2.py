def check_distance (filename) :
    indexes = {}
    counter = {}
    for val, key in enumerate('roygbv') :
        indexes[key] = val
        counter[key] = 0
    pointer = 'r'
    solution = 0
    with open(filename) as f :
        for operation in f.readline().strip() :
            counter[operation] = counter.get(operation, 0) + 1
        new_pattern = ''
        for operation in 'rvbgyo' :
            new_pattern += operation*counter[operation]
        for operation in new_pattern :
            if indexes[operation] > indexes[pointer] :
                solution += indexes[operation]-indexes[pointer]
                pointer = operation
            else :
                solution += (len(indexes)-indexes[pointer])+indexes[operation]
                pointer = operation 
    print(solution)

check_distance('20261202.1.txt')

