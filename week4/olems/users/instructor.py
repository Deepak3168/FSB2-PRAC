
from .user import User

class  Instructor(User):
    def __init__(self,name,email,phone,instructor_reg_no):
        super().__init__(name,email,phone)
        self.__instructor_reg_no = instructor_reg_no 


    @property
    def instructor_reg_no(self):
        return self.__instructor_reg_no





        