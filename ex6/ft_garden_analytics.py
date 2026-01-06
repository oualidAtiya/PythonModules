class GardenManager:
    """
    Manages a garden and provides stats through the nested GardenStats class.
    Tracks the total number of gardens managed and a shared garden network.
    """
    gardens_managed = 0
    gardens = []

    def __init__(self, name):
        """
        Initialize a GardenManager with a name and create an associated Garden.
        """
        self.__name = name
        self.__garden = Garden(name)
        GardenManager.gardens_managed += 1

    def get_name(self):
        """
        Return the name of the garden manager.
        """
        return self.__name

    def get_garden(self):
        """
        Return the Garden instance managed by this manager.
        """
        return self.__garden

    class GardenStats:
        """
        Provides static methods for displaying and validating garden
        statistics.
        """
        @staticmethod
        def plants_in_garden(garden_manager):
            """
            Display all plants currently in the given garden manager's garden.
            """
            print(f"=== {garden_manager.get_name()}'s Garden Report ===")
            print("Plants in garden:")
            for plant in garden_manager.get_garden().get_list_plants():
                print(plant.get_infos())
            print()

        @staticmethod
        def plants_details():
            """
            Display global plant statistics including counts and total growth.
            """
            print(f"Plants added: {Garden.count_plant}, ", end="")
            print(f"Total growth: {Garden.total_growth}cm")
            print(f"Plant types: {Plant.count_regular} regular, ", end="")
            print(f"{Plant.count_flowering} flowering, ", end="")
            print(f"{Plant.count_prize} prize flowers\n")

        @staticmethod
        def height_test(garden_manager):
            """
            Validate that no plant in the garden has a negative height.
            """
            for plant in garden_manager.get_garden().get_list_plants():
                if (plant.get_height() < 0):
                    return "False"
            return "True"

        @staticmethod
        def garden_scores():
            """
            Display total height scores for all gardens in the network.
            """
            print("Garden scores", end="")
            for garden in GardenManager.gardens:
                print(f" - {garden.get_manager()} : ", end="")
                print(f"{garden.get_total_height()}", end="")
            print()

        @staticmethod
        def display_total():
            """
            Display the total number of gardens managed.
            """
            print(f"Total gardens managed: {GardenManager.gardens_managed}")

    @classmethod
    def create_garden_network(cls, garden):
        """
        Add a garden to the shared garden network.
        """
        cls.gardens += [garden]

    def grow_plants(self):
        """
        Trigger growth for all plants in the managed garden.
        """
        print(f"\n{self.__name} is helping all plants grow..")
        self.__garden.grew()

    def add_plant_to_garden(self, plant, is_print):
        """
        Add a plant to the garden and optionally print confirmation.
        """
        self.__garden.add_plant_to_list(plant)
        if (is_print):
            print(f"Added {plant.get_name()} to {self.__name}'s garden")


class Garden:
    """
    Represents a garden containing plants and tracks global growth statistics.
    """
    count_plant = 0
    total_growth = 0

    def __init__(self, manager):
        """
        Initialize a garden with a manager name.
        """
        self.__manager = manager
        self.__list_plants = []

    def get_list_plants(self):
        """
        Return the list of plants in the garden.
        """
        return self.__list_plants

    def get_manager(self):
        """
        Return the name of the garden manager.
        """
        return self.__manager

    def add_plant_to_list(self, plant):
        """
        Add a plant to the garden and update the global plant count.
        """
        self.__list_plants += [plant]
        Garden.count_plant += 1

    def get_total_height(self):
        """
        Calculate and return the total height of all plants in the garden.
        """
        height = 0
        for plant in self.__list_plants:
            height += plant.get_height()
        return height

    def grew(self):
        """
        Grow all plants in the garden by 1cm and update total growth.
        """
        for plant in self.__list_plants:
            plant.grow()
            Garden.total_growth += 1
            print(f"{plant.get_name()} grew 1cm")
        print()


class Plant:
    """
    Base class representing a plant with a name and height.
    """
    count_regular = 0
    count_flowering = 0
    count_prize = 0

    def __init__(self, name, height):
        """
        Initialize a plant and update type-specific counters.
        """
        self.__name = name
        self.__height = height

        if (self.__class__.__name__ == "Plant"):
            Plant.count_regular += 1
        elif (self.__class__.__name__ == "FloweringPlant"):
            Plant.count_flowering += 1
        else:
            Plant.count_prize += 1

    def get_infos(self):
        """
        Return a formatted string with plant information.
        """
        return f"- {self.__name}: {self.__height}cm"

    def get_name(self):
        """
        Return the plant's name.
        """
        return self.__name

    def get_height(self):
        """
        Return the plant's height.
        """
        return self.__height

    def grow(self):
        """
        Increase the plant's height by 1cm.
        """
        self.__height += 1


class FloweringPlant(Plant):
    """
    A plant that produces flowers of a specific color.
    """
    def __init__(self, name, height, color):
        """
        Initialize a flowering plant with a color.
        """
        super().__init__(name, height)
        self.__color = color

    def get_infos(self):
        """
        Return formatted plant information including flower color.
        """
        return f"{super().get_infos()}, {self.__color} flowers (blooming)"


class PrizeFlower(FloweringPlant):
    """
    A flowering plant that awards prize points.
    """
    def __init__(self, name, height, color,  prize_points):
        """
        Initialize a prize flower with prize points.
        """
        super().__init__(name, height, color)
        self.__prize_points = prize_points

    def get_infos(self):
        """
        Return formatted plant information including prize points.
        """
        return f"{super().get_infos()}, Prize points: {self.__prize_points}"


print("=== Garden Management System Demo ===\n")
g1 = GardenManager("Alice")
g2 = GardenManager("Bob")
plant = Plant("Oak Tree", 100)
flowering_plant = FloweringPlant("Rose", 25, "red")
prize_flower = PrizeFlower("Sunflower", 50, "yellow", 10)

g1.add_plant_to_garden(plant, 1)
g1.add_plant_to_garden(flowering_plant, 1)
g1.add_plant_to_garden(prize_flower, 1)
g1.grow_plants()
g1.GardenStats.plants_in_garden(g1)
g1.GardenStats.plants_details()

g2.add_plant_to_garden(plant, 0)
print(f"Height validation test: {g1.GardenStats.height_test(g1)}")
GardenManager.create_garden_network(g1.get_garden())
GardenManager.create_garden_network(g2.get_garden())
GardenManager.GardenStats.garden_scores()
GardenManager.GardenStats.display_total()
