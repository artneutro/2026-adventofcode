def execute(operator, value) :
	if operator == '[bksp]' :
		if len(str(value)) > 1 :
			return int(str(value)[:-1])
		else :
			return 0
	elif operator == '[oct]' :
		result = int(oct(value)[2:])
		if len(str(result)) > 4 :
			return value
		else :
			return result
	elif '->' in operator :
		str_value = str(value)
		index = 0
		while index < len(str_value) : 
			if str_value[index] == operator[1] :
				str_value = str_value[:index] + operator[4] + str_value[index+1:]
			index += 1
		return int(str_value)
	elif '/' in operator :
		result = value//int(operator[2])
		if len(str(result)) > 4 :
			return value
		else :
			return result
	elif '*' in operator :
		result = value*int(operator[2:-1])
		if len(str(result)) > 4 :
			return value
		else :
			return result
	else :
		if value == 0 :
			return int(operator[1:-1])
		else :
			result = int(str(value)+operator[1:-1])
			if len(str(result)) > 4 :
				return value
			else :
				return result
	return value

def possible_outcomes(line) :
	found = {}
	paths = [[0, 0]]
	while len(paths) > 0 :
		# Now uses DFS to get solutions fast
		next_path = paths.pop(-1)
		# Sentinel is now repeated values in found dict
		if next_path[0] not in found :
			found[next_path[0]] = 1
			for item in line :
				paths.append([execute(item, next_path[0]), next_path[1]+1])
	return sum(found.keys())

def main() :
	with open('20261205.txt') as f :
		line = f.readline().strip().split(' ')
		print(possible_outcomes(line))

if __name__ == '__main__':
	main()




