#!/usr/bin/env python3

class SecurePlant:
    def __init__(self, name, height, age):
        self.__name = name
        self.__height = height
        self.__age = age
        print(f"Plant created: {name}")

    def get_height(self):
        return self.__height

    def set_height(self, height):
        if (height >= 0):
            self.__height = height
            print(f"Height updated: {height}cm [OK]")
        else:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")

    def get_age(self):
        return self.__age

    def getName(self):
        return self.__name

    def set_age(self, age):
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
name = p0.getName()
print()
print(f"Current plant: {name} ({p0.get_height()}cm, {p0.get_age()} days)")
