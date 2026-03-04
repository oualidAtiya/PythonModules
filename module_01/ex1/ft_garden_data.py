class Plant:
    """
    Represents a plant with basic identifying information.
    """
    def __init__(self, name, height, age):
        """
        Initialize a plant with name, height (cm), and age (days).
        """
        self.__name = name
        self.__height = height
        self.__age = age

    def display_infos(self):
        """
        Display the plant's information.
        """
        print(f"{self.__name}: {self.__height}cm, {self.__age} days old")


p1 = Plant("Rose", 25, 30)
p2 = Plant("Sunflower", 80, 45)
p3 = Plant("Cactus", 15, 120)

print("=== Garden Plant Registry ===")
p1.display_infos()
p2.display_infos()
p3.display_infos()
