
from .user import User

class Student(User):
    def __init__(self,name,email,phone,reg_no):
        super().__init__(name,email,phone)
        self.__reg_no = reg_no 

    @property
    def reg_no(self):
        return self.__reg_no


    

