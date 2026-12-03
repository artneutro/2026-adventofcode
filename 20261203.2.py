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
			print(x, y)
			for internal_x in range(len(grid)) :
				for internal_y in range(1, len(grid[0])) :
					if x+internal_x < len(grid) and y+internal_y < len(grid[0]) and x+internal_y < len(grid) and y-internal_x >= 0 and x+internal_x+internal_y < len(grid) and y+internal_y-internal_x >= 0 :
						# (x, y) (x+n, y+m)
						# (x+m, y-n) (x+n+m, y+m-n)
						if is_square(grid, x, y, x+internal_x, y+internal_y, x+internal_y, y-internal_x, x+internal_x+internal_y, y+internal_y-internal_x) :
							solution += 1
			x += 1
		y += 1
	return solution

def main() :
	with open('20261203.txt') as f :
		grid = []
		for line in f.readlines() :
			grid.append(list(line.strip()))
		print(count_squares(grid))

if __name__ == '__main__':
	main()




