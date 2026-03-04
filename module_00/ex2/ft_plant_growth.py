class Plant:
    """
    Represents a plant that can grow and age over time.
    """
    def __init__(self, name, height, age):
        """
        Initialize a plant with name, height (cm), and age (days).
        """
        self.__name = name
        self.__height = height
        self.__age = age

    def grow(self):
        """
        Increase the plant's height by 1cm.
        """
        self.__height += 1

    def age(self):
        """
        Increase the plant's age by 1 day.
        """
        self.__age += 1

    def growth(self):
        """
        Apply one growth cycle: the plant grows and ages.
        """
        self.grow()
        self.age()

    def get_info(self):
        """
        Display the plant's current information.
        """
        print(f"{self.__name}: {self.__height}cm, {self.__age} days old")


plant_list = [
    Plant("Rose", 25, 30),
    Plant("Sunflower", 80, 45),
    Plant("Cactus", 15, 120)
]
print("=== Day 1 ===")
for p in plant_list:
    p.get_info()
    for i in [1, 2, 3, 4, 5, 6]:
        p.growth()
print("=== Day 7 ===")
for p in plant_list:
    p.get_info()
print(f"Growth this week: +{i * 3}cm")
