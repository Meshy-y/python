class Plant:
	def __init__(self, name: str, height: float, age: int, growth: float = 0.8) -> None:
		self.name = name
		self.height = float(height)
		self.age = age
		self.growth = growth

	def grow(self) -> None:
		self.height = round(self.height + self.growth, 1)

	def dayz(self) -> None:
		self.age += 1

	def show(self) -> None:
		print(f"{self.name}: {self.height}cm, {self.age} days old")

if __name__ == "__main__":
	plant_specs = [

		("Rose", 25, 30),
		("Oak", 200, 365),
		("Cactus", 5, 90),
		("Sunflower", 80, 40),
		("Fern", 15, 120),
	]
	plants = [Plant(name, height, age) for name, height, age in plant_specs]

	print("=== Plant Factory Output ===")
	for plant in plants:
		print("Created: ", end="")
		plant.show()