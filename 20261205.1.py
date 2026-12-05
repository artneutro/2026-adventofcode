def execute(operator, value) :
	# Execute function based on operator
	if operator == '[bksp]' :
		if len(str(value)) > 1 :
			return int(str(value)[:-1])
		else :
			return 0
	elif operator == '[oct]' :
		return int(oct(value)[2:])
	elif '->' in operator :
		str_value = str(value)
		index = 0
		while index < len(str_value) : 
			if str_value[index] == operator[1] :
				str_value = str_value[:index] + operator[4] + str_value[index+1:]
			index += 1
		return int(str_value)
	elif '/' in operator :
		return value//int(operator[2])
	elif '*' in operator :
		return value*int(operator[2:-1])
	else :
		if value == 0 :
			return int(operator[1:-1])
		else :
			return int(str(value)+operator[1:-1])
	return value

def possible_outcomes(line) :
	solutions = {}
	# Use BFS to get all possible solutions 
	paths = [[0, 0]]
	while len(paths) > 0 :
		next_path = paths.pop(0)
		# Capped to 3 button pushes
		if next_path[1] == 3 :
			solutions[next_path[0]] = solutions.get(next_path[0], 0) + 1
		else :
			# Create new paths if length is less than 3
			for item in line :
				paths.append([execute(item, next_path[0]), next_path[1]+1])
	return sum(solutions.keys())

def main() :
	with open('20261205.txt') as f :
		line = f.readline().strip().split(' ')
		print(possible_outcomes(line))

if __name__ == '__main__':
	main()







