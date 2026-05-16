from animal import Animal, Cat, Dog

my_cat = Cat("Tom")
my_dog = Dog("Scooby-Doo")

neighbours_dog = Dog("Spike")

my_dog.dog_sees(neighbours_dog)
my_dog.dog_sees(my_cat)
my_cat.cat_sees(my_dog)
my_cat.cat_sees(my_cat)
my_cat.cat_sees(neighbours_dog)