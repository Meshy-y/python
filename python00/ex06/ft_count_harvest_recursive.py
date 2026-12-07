def count_harvest(day, input_int):
	if day > input_int:
		print("Harvest time!")
		return

	print(f"Day {day}")
	count_harvest(day + 1, input_int)


input_int = int(input("Days until harvest: "))
count_harvest(1, input_int)