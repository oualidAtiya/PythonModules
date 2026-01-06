#!/usr/bin/env python3

class Plant:
    count = 0

    def __init__(self, name, height, age):
        self.__name = name
        self.__height = height
        self.__age = age
        print(f"Created: {name} ({height}cm, {age} days)")
        Plant.count += 1

    def get_info(self):
        print(f"{self.__name}: {self.__height}cm, {self.__age} days old")


print("=== Plant Factory Output ===")
plant_list = [
    Plant("Rose", 25, 30),
    Plant("Sunflower", 80, 45),
    Plant("Cactus", 15, 120),
    Plant("Flower", 30, 60),
    Plant("Croton", 22, 90)
]
print(f"\nTotal plants created: {Plant.count}")
