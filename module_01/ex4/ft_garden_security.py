class SecurePlant:
    """
    Represents a plant with secure access to its attributes.
    Prevents invalid updates such as negative height or age.
    """
    def __init__(self, name, height, age):
        """
        Initialize a SecurePlant with name, height, and age.
        """
        self.__name = name
        self.__height = height
        self.__age = age
        print(f"Plant created: {name}")

    def get_height(self):
        """
        Return the current height of the plant.
        """
        return self.__height

    def set_height(self, height):
        """
        Update the plant's height if the value is non-negative.
        """
        if (height >= 0):
            self.__height = height
            print(f"Height updated: {height}cm [OK]")
        else:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")

    def get_age(self):
        """
        Return the current age of the plant.
        """
        return self.__age

    def get_name(self):
        """
        Return the name of the plant.
        """
        return self.__name

    def set_age(self, age):
        """
        Update the plant's age if the value is non-negative.
        """
        if (age >= 0):
            self.__age = age
            print(f"Age updated: {age} days [OK]")
        else:
            print(
                f"Invalid operation attempted: age {age} days old [REJECTED]" +
                "Security: Negative age rejected"
            )


print("=== Garden Security System ===")

p0 = SecurePlant("Rose", 0, 0)

p0.set_height(25)
p0.set_age(30)
print()
p0.set_height(-5)
name = p0.get_name()
print()
print(f"Current plant: {name} ({p0.get_height()}cm, {p0.get_age()} days)")
