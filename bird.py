class Parrot:
    species='Bird'

    def __init__(self, name, age):
        self.name=name
        self.age=age

blu=Parrot('Blu', 10)
woo=Parrot('Woo', 20)

print("Blu is a ", woo.species)
print(f"Blu's name is: {blu.name}\nBlu's age is: {blu.age}\n")

print("\nWoo is a ", blu.species)
print(f"woo's name is: {woo.name}\nwoo's age is: {woo.age}")