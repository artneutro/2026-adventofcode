def is_square(grid, x1, y1, x2, y2, x3, y3, x4, y4) :
	if grid[x1][y1] == '#' and grid[x2][y2] == '#' and grid[x3][y3] == '#' and grid[x4][y4] == '#' :
		return True
	else :
		return False

def count_squares(grid) :
	solution = 0
	y = 0
	while y < len(grid[0]) :
		x = 0
		while x < len(grid) :
			for item in range(1, len(grid)-x-1) :
				if y+item < len(grid[0]) and x+item < len(grid) :
					if is_square(grid, x, y, x, y+item, x+item, y, x+item, y+item) :
						solution += 1
			x += 1
		y += 1
	return solution

def main() :
	with open('20261203.txt') as f :
		grid = []
		for line in f.readlines() :
			grid.append(list(line))
		print(count_squares(grid))

if __name__ == '__main__':
	main()
