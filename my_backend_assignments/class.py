# this is my class name for animal where
# i look at various features to determine which is best to consume
class Animal:
    name:str
    color:str
    walk:bool
    gender:str

    # here i define my init function and also assign attributes to my objects
    def __init__(self,name,color,walk,gender):
        self.name = name
        self.color = color
        self.walk = walk
        self.gender = gender


    # creating my animal now
cat = Animal(name = "lilly",color = "ash",walk = True,gender = "female")
print(cat.name, cat.color, cat.walk, cat.gender)







