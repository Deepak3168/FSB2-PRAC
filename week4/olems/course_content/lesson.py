

class Lesson:
    def __init__(self,name,id):
        self.name = name
        self.id = id 
        self.__excercises = []


    @property 
    def excercises(self):
        return self.__excercises 


    def add_excercise(self,name,content)
