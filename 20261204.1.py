def get_solution(path) :
  # Try with each size until finding a solution
	for size in range(1, len(path)) :
		index = 0
		while index+size < len(path) :
			part1 = path[index:index+size]
			part2 = path[index+size:index+2*size]
			iterator = 0
			while iterator < len(part2) :
				if part1[iterator] != part2[iterator] :
					break
				iterator += 1
			if iterator != len(part2) :
				break
			index += size
		if index+size >= len(path) :
			return size
	return len(path)

def instructions_cost(line) :
	solution = 99999999999999999999
	operators = {}
	op = []
	# Base cases
	set_line = set(line)
	if len(set_line) == 1 : 
		return 1
	if len(set_line) == 2 : 
		if '?' in set_line : 
			return 1 
	# Check how many operations and how many times
	index = 0
	while index < len(line) :
		if line[index] != '?' :
			operators[line[index]] = operators.get(line[index], 0) + 1
			if operators[line[index]] == 1 :
				op.append(line[index])
		index += 1
	# Generate all possible patterns with existing operators
	paths = [[line, 0]]
	while len(paths) > 0 :
		next_path = paths.pop(0)
		# Reached end, check repeated pattern
		if next_path[1] == len(next_path[0]) :
			next_solution = get_solution(next_path[0])
			if solution > next_solution :
				solution = next_solution
		# Haven't reached end, store next paths
		else :
			if next_path[0][next_path[1]] == '?' :
				for item in op :
					paths.append([next_path[0][:next_path[1]]+item+next_path[0][next_path[1]+1:],next_path[1]+1])
			else :
				paths.append([next_path[0],next_path[1]+1])
	return solution

def main() :
	with open('20261204.txt') as f :
		solution = 0
		for line in f.readlines() :
			new_solution = instructions_cost(line.strip())
			solution += new_solution
		print(solution)

if __name__ == '__main__':
	main()

