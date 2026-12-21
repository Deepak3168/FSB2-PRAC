from datetime import datetime 
from users import Instructor
from .category import Category

class Course:
    CURRENT_COURSE_ID = 0 
    def __init__(self,name,description,category):
        self.name = name 
        self.description = description 
        self.category = category
        self.__instructors = [] 
        self.__created_at = datetime.now()
        self.__course_id = Course.CURRENT_COURSE_ID+1 


    def add_instructor(self,instructor):
        if isinstance(instructor,Instructor):
            self.__instructors.append(instructor)
            return True
        else:
            print("Cannot add to instructor since not an instance of Instructor")
            return False


    def remove_instructor(self,instructor):
        try:
            self.__instructors.remove(instructor)
            return True 
        except ValueError as e :
            print(e)
            return False 


    def update_category (self,category):
        if isinstance(category,Category):
            self.category = category 
            return True 
        else:
            print("Cannot add Category since not an instance of category")
            return False

    @property 
    def course_id(self):
        return self.__course_id

    @property
    def instructors(self):
        return self.__instructors
        

