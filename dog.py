class Dog:
    species='dog'

    def __init__(self, breed, avgage,):
        self.breed=breed
        self.avgage=avgage

tyler=Dog('golden retriever', 20)
cookie=Dog('poodle', 15)

print(f"Tyler is a {Dog.species}. His breed is {tyler.breed} and lives to around {tyler.avgage} ")
print(f"\ncookie is a {Dog.species}. His breed is {cookie.breed} and lives to around {cookie.avgage} ")
