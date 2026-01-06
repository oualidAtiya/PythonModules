class Plant:
    """
    Base class representing a generic plant with a name, height, and age.
    """
    def __init__(self, name, height, age):
        """
        Initialize a plant with name, height (cm), and age (days).
        """
        self._name = name
        self._height = height
        self._age = age

    def display_infos(self):
        """
        Display basic information about the plant.
        """
        print(f"{self._name} ({self.__class__.__name__}) ", end="")
        print(f"{self._height} cm, {self._age} days", end="")


class Flower(Plant):
    """
    Represents a flowering plant with a specific color.
    """
    def __init__(self, name, height, age, color):
        """
        Initialize a flower with a color attribute.
        """
        super().__init__(name, height, age)
        self.__color = color

    def bloom(self):
        """
        Simulate the flower blooming.
        """
        print(f"{self._name} is blooming beautifully!\n")

    def display_infos(self):
        """
        Display flower information including its color.
        """
        super().display_infos()
        print(f", {self.__color} color")


class Tree(Plant):
    """
    Represents a tree with a trunk diameter capable of producing shade.
    """
    def __init__(self, name, height, age, trunk_diameter):
        """
        Initialize a tree with trunk diameter.
        """
        super().__init__(name, height, age)
        self.__trunk_diameter = trunk_diameter

    def produce_shade(self):
        """
        Calculate and display the shade area produced by the tree.
        """
        radius = self.__trunk_diameter / 100
        shade_area = 3.14 * (radius ** 2) * 100
        # replace int with format
        print(f"{self._name} provides {shade_area:.0f}", end="")
        print("square meters of shade\n")

    def display_infos(self):
        """
        Display tree information including trunk diameter.
        """
        super().display_infos()
        print(f", {self.__trunk_diameter} cm diameter")


class Vegetable(Plant):
    """
    Represents a vegetable with a harvest season and nutritional value.
    """
    def __init__(self, name, height, age,  harvest_season, nutritional_value):
        """
        Initialize a vegetable with harvest season and nutritional value.
        """
        super().__init__(name, height, age)
        self.__harvest_season = harvest_season
        self.__nutritional_value = nutritional_value

    def display_infos(self):
        """
        Display vegetable information including harvest season.
        """
        super().display_infos()
        print(f", {self.__harvest_season}")

    def print_nutritional_value(self):
        """
        Display the nutritional value of the vegetable.
        """
        print(f"{self._name} is rich in {self.__nutritional_value}")


flower1 = Flower("Rose", 25, 30, "red")
flower2 = Flower("Sunflower", 60, 30, "yellow")
tree1 = Tree("Oak", 500, 1825, 50)
tree2 = Tree("Pine", 140, 1330, 80)
vegetable1 = Vegetable("Tomato", 80, 90, "summer harvest", "vitamin C")
vegetable2 = Vegetable("Orange", 30, 50, "Winter harvest", "vitamin D")

flower1.display_infos()
flower1.bloom()
tree1.display_infos()
tree1.produce_shade()
vegetable1.display_infos()
vegetable1.print_nutritional_value()
