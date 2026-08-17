class parrot:
    species = "bird"
    def __init__(self,name,age):
        self.name = name
        self.age = age
ob = parrot("peter",3)
obj = parrot("bob",5)
print("the name of my parrot is ",ob.name)
print("the age of me parrot is ",ob.age)
print("the species of this parrot is",ob.species)
print("the name of my parrot is ",obj.name)
print("the age of me parrot is ",obj.age)
print("the species of this parrot is",obj.species)